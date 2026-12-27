
from pathlib import Path

import streamlit as st
from ultralytics import YOLO
from PIL import Image

MODEL_PATH = Path(__file__).resolve().with_name("road_damage_yolo11n.pt")


@st.cache_resource
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Trained model checkpoint not found: {MODEL_PATH}")
    return YOLO(str(MODEL_PATH))

CLASS_NAMES = {
    0: "Longitudinal Crack",
    1: "Transverse Crack",
    2: "Alligator Crack",
    3: "Pothole"
}


def detect_road_damage(image):

    model = load_model()
    results = model.predict(
        source=image,
        imgsz=640,
        conf=0.25,  # Temporary debugging threshold
        iou=0.45,
        verbose=False
    )

    result = results[0]

    print("\n---------- DETECTION RESULTS ----------")
    print("Model classes:", model.names)
    print("Number of detections:", len(result.boxes))

    detections = []

    for box in result.boxes:

        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        class_name = CLASS_NAMES.get(
            class_id, f"Class {class_id}"
        )

        detection = {
            "class_id": class_id,
            "class_name": class_name,
            "confidence": round(confidence, 5),
            "bbox": [
                round(x1, 2),
                round(y1, 2),
                round(x2, 2),
                round(y2, 2)
            ]
        }

        detections.append(detection)
        print(detection)

    if not detections:
        print("No road damage detected.")

    # Generate annotated image
    annotated_array = result.plot()

    annotated_image = Image.fromarray(
        annotated_array[:, :, ::-1]
    )

    print("---------------------------------------\n")

    return detections, annotated_image
