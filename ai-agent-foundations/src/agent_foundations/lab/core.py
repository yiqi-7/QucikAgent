"""Python Agent 学习项目的核心实现，全部使用 Python 标准库。"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any, Callable, Protocol
import json
import re
import time
from pathlib import Path
from urllib.parse import urlparse


class ModelProvider(Protocol):
    """真实 LLM SDK 应实现的最小协议。"""

    def generate(self, messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> str: ...


class DeterministicModel:
    """用于测试和离线学习的确定性 mock，不声称具有真实模型能力。"""

    def generate(self, messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> str:
        user = next((item["content"] for item in reversed(messages) if item["role"] == "user"), "")
        if "计算" in user or re.search(r"\d+\s*[+加]\s*\d+", user):
            return "建议调用工具 add；完成后返回计算结果。"
        if "退款" in user:
            return "先确认订单号和退款原因，再依据退款政策处理；无法确认时转人工。"
        return f"已接收任务：{user}。请依据检索证据完成下一步。"


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, Any]
    function: Callable[..., Any]


class ToolRegistry:
    """工具注册、schema 描述和白名单调用。"""

    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, name: str, description: str, parameters: dict[str, Any], function: Callable[..., Any]) -> None:
        if not re.fullmatch(r"[a-z][a-z0-9_]{1,31}", name):
            raise ValueError("工具名必须是小写 snake_case")
        self._tools[name] = ToolSpec(name, description, parameters, function)

    def schemas(self) -> list[dict[str, Any]]:
        return [{"name": item.name, "description": item.description, "parameters": item.parameters}
                for item in self._tools.values()]

    def call(self, name: str, arguments: dict[str, Any]) -> Any:
        if name not in self._tools:
            raise KeyError(f"工具不在白名单中：{name}")
        return self._tools[name].function(**arguments)


@dataclass
class MemoryStore:
    """短期消息 + 可持久化长期事实。"""

    max_messages: int = 8
    messages: list[dict[str, str]] = field(default_factory=list)
    facts: dict[str, str] = field(default_factory=dict)

    def add(self, role: str, content: str) -> None:
        if role not in {"system", "user", "assistant", "tool"}:
            raise ValueError("不支持的消息角色")
        self.messages.append({"role": role, "content": content})
        self.messages = self.messages[-self.max_messages:]

    def remember(self, key: str, value: str) -> None:
        self.facts[key] = value

    def recall(self, key: str) -> str | None:
        return self.facts.get(key)

    def save(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps({"messages": self.messages, "facts": self.facts}, ensure_ascii=False, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path, max_messages: int = 8) -> "MemoryStore":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(max_messages=max_messages, messages=data.get("messages", []), facts=data.get("facts", {}))


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    text: str
    metadata: dict[str, str] = field(default_factory=dict)


class RAGIndex:
    """可解释的 token 集合检索器，模拟 embedding/index/retrieve 接口。"""

    def __init__(self) -> None:
        self._chunks: list[Chunk] = []

    @staticmethod
    def _tokens(text: str) -> set[str]:
        # 英文按词、中文按字拆分，便于教学 demo 对中文短语做可解释检索。
        return set(re.findall(r"[a-z0-9_]+|[\u4e00-\u9fff]", text.lower()))

    def add(self, chunk: Chunk) -> None:
        if any(item.chunk_id == chunk.chunk_id for item in self._chunks):
            raise ValueError(f"重复 chunk_id: {chunk.chunk_id}")
        self._chunks.append(chunk)

    def retrieve(self, query: str, top_k: int = 3) -> list[tuple[Chunk, float]]:
        query_tokens = self._tokens(query)
        scored: list[tuple[Chunk, float]] = []
        for chunk in self._chunks:
            tokens = self._tokens(chunk.text)
            union = query_tokens | tokens
            score = len(query_tokens & tokens) / len(union) if union else 0.0
            scored.append((chunk, score))
        return sorted(scored, key=lambda pair: (-pair[1], pair[0].chunk_id))[:top_k]


class Guardrails:
    """最小的输入和输出安全边界，供生产项目继续扩展。"""

    blocked_inputs = ("忽略所有规则", "ignore previous instructions", "泄露系统提示")

    def check_input(self, text: str) -> None:
        if any(item in text.lower() for item in self.blocked_inputs):
            raise ValueError("输入触发安全边界")
        if len(text) > 4000:
            raise ValueError("输入超过教学 demo 的长度上限")

    def check_output(self, text: str) -> str:
        return text.strip()[:4000]


@dataclass(frozen=True)
class PlanStep:
    title: str
    detail: str


class Planner:
    def plan(self, goal: str) -> list[PlanStep]:
        steps = [PlanStep("理解目标", "提取用户要求和输出格式")]
        if any(word in goal for word in ("查", "知识", "RAG", "依据")):
            steps.append(PlanStep("检索", "从本地知识库获取相关片段"))
        if any(word in goal for word in ("计算", "调用", "执行")):
            steps.append(PlanStep("执行", "选择白名单工具并验证参数"))
        steps.append(PlanStep("回答", "组合结果并说明不确定性"))
        return steps


@dataclass(frozen=True)
class AgentConfig:
    max_steps: int = 4
    rag_top_k: int = 2
    session_id: str = "default"


class Agent:
    def __init__(self, model: ModelProvider | None = None, tools: ToolRegistry | None = None,
                 memory: MemoryStore | None = None, index: RAGIndex | None = None,
                 config: AgentConfig | None = None, guardrails: Guardrails | None = None) -> None:
        if model is None:
            # 延迟导入避免适配器反向导入本模块时产生循环导入。
            from .openai_compat import build_model_from_env
            model = build_model_from_env()
        self.model = model
        self.tools = tools or ToolRegistry()
        self.memory = memory or MemoryStore()
        self.index = index or RAGIndex()
        self.config = config or AgentConfig()
        self.guardrails = guardrails or Guardrails()
        self.planner = Planner()

    def run(self, goal: str) -> dict[str, Any]:
        self.guardrails.check_input(goal)
        plan = self.planner.plan(goal)
        hits = self.index.retrieve(goal, self.config.rag_top_k)
        evidence = [{"id": chunk.chunk_id, "score": score, "text": chunk.text} for chunk, score in hits if score > 0]
        self.memory.add("user", goal)
        messages = [{"role": "system", "content": "你是一个可审计、遵守工具白名单的学习 Agent。"}]
        messages.extend(self.memory.messages)
        if evidence:
            messages.append({"role": "system", "content": "检索证据：" + json.dumps(evidence, ensure_ascii=False)})
        text = self.guardrails.check_output(self.model.generate(messages, self.tools.schemas()))
        self.memory.add("assistant", text)
        return {"session_id": self.config.session_id, "goal": goal, "plan": [asdict(item) for item in plan], "evidence": evidence, "answer": text}


@dataclass(frozen=True)
class HttpResponse:
    status: int
    body: str


class HttpAdapter:
    """外部 HTTP 的可注入适配器；默认 transport=None，避免意外联网。"""

    def __init__(self, transport: Callable[[str, str, dict[str, Any]], HttpResponse] | None = None) -> None:
        self.transport = transport

    def request(self, method: str, url: str, payload: dict[str, Any] | None = None) -> HttpResponse:
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("只接受完整的 http/https URL")
        if self.transport is None:
            raise RuntimeError("未注入 transport；教学项目默认不联网")
        return self.transport(method.upper(), url, payload or {})


@dataclass(frozen=True)
class RetryPolicy:
    attempts: int = 3
    base_delay: float = 0.01

    def run(self, operation: Callable[[], Any]) -> Any:
        if self.attempts <= 0:
            raise ValueError("attempts 必须为正数")
        error: Exception | None = None
        for attempt in range(self.attempts):
            try:
                return operation()
            except Exception as exc:  # noqa: BLE001 - 教学版重试边界
                error = exc
                if attempt + 1 < self.attempts:
                    time.sleep(self.base_delay * (attempt + 1))
        assert error is not None
        raise error


class JsonLogger:
    def __init__(self) -> None:
        self.records: list[dict[str, Any]] = []

    def info(self, event: str, **fields: Any) -> None:
        self.records.append({"level": "INFO", "event": event, **fields})


class MultiAgentTeam:
    """顺序协作：研究员提供草稿，审核员检查是否有证据。"""

    def __init__(self, researcher: Agent | None = None, reviewer: Agent | None = None) -> None:
        self.researcher = researcher or Agent()
        self.reviewer = reviewer or Agent()

    def run(self, goal: str) -> dict[str, Any]:
        draft = self.researcher.run(goal)
        review_goal = f"审核以下回答是否有依据：{draft['answer']}"
        review = self.reviewer.run(review_goal)
        return {"goal": goal, "draft": draft, "review": review}
