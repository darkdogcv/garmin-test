from app.analytics.scoring import calculate_score, recommendation
from app.decision.models import Decision


def evaluate(data) -> Decision:
    """
    Evaluate athlete readiness and return a structured decision.
    """

    score, reasons = calculate_score(data)

    return Decision(
        score=score,
        recommendation=recommendation(score),
        reasons=reasons,
    )
