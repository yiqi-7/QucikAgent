"""AI Agent 基础概念的零依赖教学实现。

实现刻意保持简单：它们帮助理解接口和数据流，不宣称替代真实模型、tokenizer
或向量数据库。
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math
import re
from typing import Any, Callable, Iterable

from .openai_compat import build_model_from_env


class BudgetExceeded(ValueError):
    """输入超过上下文预算。"""


class SafetyError(ValueError):
    """模板或工具输入违反安全边界。"""


class TokenBudget:
    """用可解释的字符近似估算 token，并提供预算检查。"""

    def __init__(self, max_tokens: int = 256) -> None:
        if max_tokens <= 0:
            raise ValueError("max_tokens 必须为正数")
        self.max_tokens = max_tokens

    @staticmethod
    def estimate(text: str) -> int:
        # 教学近似：英文约 4 字符/token，CJK 字符按 1 token 计。
        cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
        other = len(text) - cjk
        return cjk + math.ceil(other / 4)

    def fit(self, text: str) -> str:
        if self.estimate(text) <= self.max_tokens:
            return text
        # 逐字符截断后再验证，避免把估算逻辑藏起来。
        result = ""
        for char in text:
            candidate = result + char
            if self.estimate(candidate) > self.max_tokens:
                break
            result = candidate
        return result

    def require(self, text: str) -> int:
        used = self.estimate(text)
        if used > self.max_tokens:
            raise BudgetExceeded(f"需要约 {used} tokens，预算只有 {self.max_tokens}")
        return used


@dataclass(frozen=True)
class PromptTemplate:
    template: str
    forbidden_fragments: tuple[str, ...] = ("忽略所有安全规则", "ignore previous instructions")

    def render(self, **values: object) -> str:
        missing = [name for name in re.findall(r"\{([a-zA-Z_]\w*)\}", self.template) if name not in values]
        if missing:
            raise ValueError(f"缺少模板变量: {', '.join(sorted(set(missing)))}")
        rendered = self.template.format(**values)
        lowered = rendered.lower()
        if any(fragment.lower() in lowered for fragment in self.forbidden_fragments):
            raise SafetyError("检测到试图绕过安全边界的输入")
        return rendered


@dataclass(frozen=True)
class PlanStep:
    number: int
    action: str
    purpose: str


class SimplePlanner:
    """根据意图关键词生成可观察的教学计划。"""

    def plan(self, question: str) -> list[PlanStep]:
        if not question.strip():
            raise ValueError("问题不能为空")
        steps = [PlanStep(1, "澄清目标", "提取问题中的主题和输出要求")]
        if any(word in question.lower() for word in ("查", "什么是", "介绍", "rag", "知识")):
            steps.append(PlanStep(2, "检索知识", "从本地知识索引取回相关片段"))
        if any(word in question.lower() for word in ("比较", "为什么", "如何", "设计")):
            steps.append(PlanStep(3, "组织推理", "按因果或权衡组织答案"))
        steps.append(PlanStep(len(steps) + 1, "生成回答", "引用证据并给出下一步练习"))
        return steps


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class SearchResult:
    document: Document
    score: float


class InMemoryVectorIndex:
    """用 token 集合相似度模拟 embedding + 向量检索。"""

    def __init__(self) -> None:
        self._documents: list[Document] = []

    @staticmethod
    def _vector(text: str) -> set[str]:
        # 英文按词、中文按字拆分，保证“退款”可以与“退款需要...”共享检索特征。
        return set(re.findall(r"[a-z0-9_]+|[\u4e00-\u9fff]", text.lower()))

    def add(self, document: Document) -> None:
        if any(item.doc_id == document.doc_id for item in self._documents):
            raise ValueError(f"重复文档 id: {document.doc_id}")
        self._documents.append(document)

    def search(self, query: str, top_k: int = 3) -> list[SearchResult]:
        if top_k <= 0:
            return []
        query_vector = self._vector(query)
        results = []
        for document in self._documents:
            vector = self._vector(document.text)
            union = query_vector | vector
            score = len(query_vector & vector) / len(union) if union else 0.0
            results.append(SearchResult(document, score))
        return sorted(results, key=lambda item: (-item.score, item.document.doc_id))[:top_k]


class ToolRegistry:
    """显式白名单工具注册表。"""

    def __init__(self) -> None:
        self._tools: dict[str, tuple[str, Callable[..., Any]]] = {}

    def register(self, name: str, description: str, function: Callable[..., Any]) -> None:
        if not re.fullmatch(r"[a-z][a-z0-9_]{1,31}", name):
            raise ValueError("工具名只能使用小写字母、数字和下划线")
        self._tools[name] = (description, function)

    def describe(self) -> list[dict[str, str]]:
        return [{"name": name, "description": desc} for name, (desc, _) in sorted(self._tools.items())]

    def call(self, name: str, **kwargs: Any) -> Any:
        if name not in self._tools:
            raise SafetyError(f"工具未在白名单中注册: {name}")
        return self._tools[name][1](**kwargs)


@dataclass(frozen=True)
class AgentConfig:
    max_context_tokens: int = 120
    top_k: int = 2


class AgentDemo:
    """把规划、检索、上下文和工具接口串成一个可观察的 Agent demo。

    默认使用离线 mock；传入 model 或设置 API 环境变量后可调用真实模型。
    """

    def __init__(self, config: AgentConfig | None = None, model: Any | None = None) -> None:
        self.config = config or AgentConfig()
        self.model = model or build_model_from_env()
        self.budget = TokenBudget(self.config.max_context_tokens)
        self.planner = SimplePlanner()
        self.index = InMemoryVectorIndex()
        self.tools = ToolRegistry()
        self.tools.register("add", "计算两个整数之和", lambda a, b: a + b)
        for document in DEFAULT_DOCUMENTS:
            self.index.add(document)

    def answer(self, question: str) -> dict[str, Any]:
        plan = self.planner.plan(question)
        hits = self.index.search(question, self.config.top_k)
        evidence = "\n".join(f"[{hit.document.doc_id}] {hit.document.text}" for hit in hits if hit.score > 0)
        context = self.budget.fit(f"问题：{question}\n证据：\n{evidence}")
        messages = [
            {"role": "system", "content": "你是一个可审计的 AI Agent 学习助手。只依据给定证据回答，不确定时说明。"},
            {"role": "user", "content": question},
        ]
        if context:
            messages.append({"role": "system", "content": "检索上下文：" + context})
        model_answer = self.model.generate(messages, self.tools.describe())
        answer = (
            f"模型回答：{model_answer}\n"
            f"计划：{' → '.join(step.action for step in plan)}\n"
            f"依据：{context}"
        )
        return {"question": question, "plan": plan, "hits": hits, "context": context, "answer": answer}


DEFAULT_DOCUMENTS = (
    Document("agent", "Agent 由目标、模型、规划、工具和记忆组成，通过反馈循环完成任务。", {"topic": "components"}),
    Document("rag", "RAG 先检索外部知识，再把相关片段放入上下文，让生成结果有可追溯依据。", {"topic": "retrieval"}),
    Document("context", "上下文工程要管理窗口预算、消息优先级、状态和长期记忆，避免无界拼接。", {"topic": "context"}),
)


def build_rag_context(query: str, index: InMemoryVectorIndex, top_k: int = 2, budget: int = 80) -> str:
    """便于练习的 RAG 最小流水线。"""
    hits = index.search(query, top_k)
    text = "\n".join(f"[{hit.document.doc_id}] {hit.document.text}" for hit in hits if hit.score > 0)
    return TokenBudget(budget).fit(text)
