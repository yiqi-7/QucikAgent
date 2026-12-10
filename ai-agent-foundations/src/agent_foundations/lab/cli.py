from __future__ import annotations

import argparse
import json

from .core import Agent, Chunk, MultiAgentTeam


def make_agent() -> Agent:
    agent = Agent()
    agent.index.add(Chunk("refund", "退款需要订单号、退款原因和订单状态；无法确认时应转人工。", {"topic": "support"}))
    agent.index.add(Chunk("rag", "RAG 先检索知识，再把证据注入上下文，回答应保留来源 id。", {"topic": "rag"}))
    agent.tools.register("add", "计算两个整数之和", {"type": "object", "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}}}, lambda a, b: a + b)
    return agent


def main() -> None:
    parser = argparse.ArgumentParser(description="Python Agent Lab 离线 CLI")
    parser.add_argument("goal", nargs="*", default=["如何处理退款问题？"])
    parser.add_argument("--team", action="store_true", help="运行研究员和审核员协作")
    args = parser.parse_args()
    goal = " ".join(args.goal)
    if args.team:
        result = MultiAgentTeam(make_agent(), make_agent()).run(goal)
    else:
        result = make_agent().run(goal)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
