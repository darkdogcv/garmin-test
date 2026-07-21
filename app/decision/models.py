from dataclasses import dataclass


@dataclass
class Decision:
    score: int
    recommendation: str
    reasons: list[str]
