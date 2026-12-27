from PIL import Image
from app.detector import detect_road_damage

image = Image.open("test_road.jpg").convert("RGB")

detections, annotated_image = detect_road_damage(image)

print("\nDetected damages:")

for detection in detections:
    print(detection)

annotated_image.save("detection_result.jpg")

print("\nSaved detection_result.jpg")