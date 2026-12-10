"""从仓库根目录运行：python examples/run_demo.py"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from agent_foundations.lab import Agent, Chunk, HttpAdapter, HttpResponse, MultiAgentTeam


def main() -> None:
    agent = Agent()
    agent.index.add(Chunk("support", "退款需要订单号和退款原因，无法确认时转人工。"))
    result = agent.run("如何处理退款问题？")
    print("单 Agent：")
    print(result["answer"])
    print("计划：", [item["title"] for item in result["plan"]])
    print("证据：", [item["id"] for item in result["evidence"]])

    print("\n多 Agent：")
    team_result = MultiAgentTeam(Agent(), Agent()).run("解释 RAG 的作用")
    print(team_result["review"]["answer"])

    fake_transport = lambda method, url, payload: HttpResponse(200, '{"ok": true}')
    response = HttpAdapter(fake_transport).request("POST", "https://example.test/events", {"kind": "demo"})
    print("\n注入式外部适配器：", response.status, response.body)


if __name__ == "__main__":
    main()
