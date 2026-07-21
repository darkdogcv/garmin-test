def calculate_score(data):
    score = 50
    reasons = []

    if data["sleep_duration"] >= 7 * 3600:
        score += 15
        reasons.append("+15 Sleep ≥ 7h")
    else:
        reasons.append("0 Sleep < 7h")

    if data["bb_wake"] >= 80:
        score += 15
        reasons.append(f"+15 Body Battery {data['bb_wake']}")
    else:
        reasons.append(f"0 Body Battery {data['bb_wake']}")

    if data["hrv_status"] == "Balanced":
        score += 10
        reasons.append("+10 HRV Balanced")
    else:
        reasons.append(f"0 HRV {data['hrv_status']}")

    if data["avg_stress"] < 30:
        score += 10
        reasons.append(f"+10 Stress {data['avg_stress']}")
    else:
        reasons.append(f"0 Stress {data['avg_stress']}")

    return min(score, 100), reasons


def recommendation(score):
    if score >= 80:
        return "🟢 High quality training"

    if score >= 60:
        return "🟡 Easy / Zone 2"

    return "🔴 Recovery day"
