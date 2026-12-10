"""从仓库根目录运行：python examples/run_demo.py"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from agent_foundations import AgentDemo, Document, InMemoryVectorIndex, TokenBudget, build_rag_context


def main() -> None:
    demo = AgentDemo()
    result = demo.answer("请介绍 RAG，并说明上下文预算为什么重要")
    print(result["answer"])
    print("\n工具调用 add(2, 3) =", demo.tools.call("add", a=2, b=3))
    index = InMemoryVectorIndex()
    index.add(Document("lesson", "提示词应包含角色、任务、约束和输出格式。"))
    print("\nRAG 上下文：", build_rag_context("提示词约束", index))
    print("Token 估算：", TokenBudget.estimate("Agent 用规划和工具执行任务"))


if __name__ == "__main__":
    main()
