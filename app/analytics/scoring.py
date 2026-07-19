def sleep_score(summary):
    """
    Returns sleep quality score (0-100).
    Placeholder implementation.
    """
    return 80


def hrv_score(summary):
    """
    Returns HRV score (0-100).
    Placeholder implementation.
    """
    return 80


def activity_score(summary):
    """
    Returns activity score (0-100).
    Placeholder implementation.
    """
    return 80


def stress_score(summary):
    """
    Returns stress score (0-100).
    Placeholder implementation.
    """
    return 80


def recovery_score(scores):
    """
    Calculates overall recovery score.
    """

    return round(
        scores["sleep_score"] * 0.40 +
        scores["hrv_score"] * 0.30 +
        scores["stress_score"] * 0.20 +
        scores["activity_score"] * 0.10
    )
