
def calculate_severity(detections, image_width, image_height):

    if not detections:
        return {
            "severity": "No Damage",
            "damage_count": 0,
            "damage_percentage": 0.0,
            "reason": "No road damage detected."
        }

    image_area = image_width * image_height

    # Damage type weights
    damage_weights = {
        "Longitudinal Crack": 1,
        "Transverse Crack": 2,
        "Alligator Crack": 3,
        "Pothole": 3
    }

    total_damage_area = 0
    weighted_score = 0

    for detection in detections:

        x1, y1, x2, y2 = detection["bbox"]

        box_area = max(0, x2 - x1) * max(0, y2 - y1)

        area_ratio = box_area / image_area

        total_damage_area += box_area

        damage_type = detection["class_name"]

        type_weight = damage_weights.get(damage_type, 1)

        weighted_score += type_weight * area_ratio

    damage_percentage = min(
        (total_damage_area / image_area) * 100,
        100
    )

    # Severity classification
    if weighted_score >= 0.30 or damage_percentage >= 35:
        severity = "High"

    elif weighted_score >= 0.10 or damage_percentage >= 15:
        severity = "Medium"

    else:
        severity = "Low"

    return {
        "severity": severity,
        "damage_count": len(detections),
        "damage_percentage": round(damage_percentage, 2),
        "weighted_score": round(weighted_score, 3),
        "reason": f"{len(detections)} damage detections found."
    }
