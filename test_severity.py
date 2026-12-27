
from PIL import Image
from app.detector import detect_road_damage
from app.severity import calculate_severity

image = Image.open("test_road.jpg").convert("RGB")

detections, annotated_image = detect_road_damage(image)

width, height = image.size

severity_result = calculate_severity(
    detections,
    width,
    height
)

print("\n========== SEVERITY RESULT ==========")
print(severity_result)
print("=====================================")
