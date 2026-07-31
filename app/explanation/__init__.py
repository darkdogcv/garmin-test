from app.decision.models import Decision


def build_morning_report(decision: Decision) -> str:
    """Render a deterministic coaching decision as a morning report."""
    lines = [
        "Morning Report",
        "",
        f"Recovery score: {decision.score}/100",
        f"Recommendation: {decision.recommendation}",
        "",
        "Reasons:",
    ]
    lines.extend(f"- {reason}" for reason in decision.reasons)

    return "\n".join(lines)
