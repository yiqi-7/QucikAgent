"""简单离线评估：检查答案是否有输出、是否引用检索证据。"""
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EvalResult:
    passed: bool
    score: float
    reasons: list[str]


def evaluate_run(result: dict[str, Any]) -> EvalResult:
    reasons: list[str] = []
    score = 0.0
    if result.get("answer", "").strip():
        score += 0.5
    else:
        reasons.append("答案为空")
    if result.get("evidence"):
        score += 0.5
    else:
        reasons.append("没有检索证据；对于开放事实问题应人工复核")
    return EvalResult(score == 1.0, score, reasons)
