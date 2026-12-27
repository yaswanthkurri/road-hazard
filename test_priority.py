
from PIL import Image

from app.detector import detect_road_damage
from app.severity import calculate_severity
from app.priority import calculate_priority

image = Image.open("test_road.jpg").convert("RGB")

detections, annotated_image = detect_road_damage(image)

width, height = image.size

severity_result = calculate_severity(
    detections,
    width,
    height
)

# Example: 5 means a highly important road
road_importance = 5

priority_result = calculate_priority(
    severity_result,
    road_importance
)

print("\n========== MAINTENANCE PRIORITY ==========")
print(priority_result)
print("==========================================")
