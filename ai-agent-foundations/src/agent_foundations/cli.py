from __future__ import annotations

import argparse
import json

from .core import AgentDemo
from .openai_compat import build_model_from_env


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Agent Foundations 离线教学 CLI")
    parser.add_argument("question", nargs="*", default=["什么是 RAG，为什么需要上下文工程？"])
    args = parser.parse_args()
    result = AgentDemo(model=build_model_from_env()).answer(" ".join(args.question))
    print(json.dumps({"answer": result["answer"], "plan": [step.action for step in result["plan"]]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
