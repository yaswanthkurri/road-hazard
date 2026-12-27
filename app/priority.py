
def calculate_priority(severity_result, road_importance):

    severity_scores = {
        "No Damage": 0,
        "Low": 20,
        "Medium": 50,
        "High": 80
    }

    severity = severity_result["severity"]
    damage_count = severity_result["damage_count"]

    severity_score = severity_scores.get(severity, 0)

    # Damage count contribution
    damage_score = min(damage_count * 5, 20)

    # Road importance contribution
    importance_score = road_importance * 4

    # Final priority score
    priority_score = (
        severity_score * 0.60 +
        damage_score * 0.20 +
        importance_score * 0.20
    )

    priority_score = round(priority_score, 2)

    if priority_score >= 70:
        priority = "Critical"

    elif priority_score >= 50:
        priority = "High"

    elif priority_score >= 30:
        priority = "Medium"

    else:
        priority = "Low"

    return {
        "priority_score": priority_score,
        "priority": priority,
        "severity": severity,
        "road_importance": road_importance,
        "damage_count": damage_count
    }
