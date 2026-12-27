
from ultralytics import YOLO

MODEL_PATH = "runs/detect/runs/road_damage_yolo11n-2/weights/best.pt"

model = YOLO(MODEL_PATH)

print("Model loaded successfully")
print("Classes:", model.names)

results = model.predict(
    source="test_road.jpg",
    imgsz=640,
    conf=0.001,
    iou=0.7,
    save=True,
    verbose=True
)

result = results[0]

print("\n========== DEBUG RESULTS ==========")
print("Number of detections:", len(result.boxes))

if len(result.boxes) > 0:
    for box in result.boxes:
        print(
            "Class:", model.names[int(box.cls[0])],
            "Confidence:", round(float(box.conf[0]), 5),
            "Box:", box.xyxy[0].tolist()
        )

print("===================================")
