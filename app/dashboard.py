
import streamlit as st
from PIL import Image

from app.detector import detect_road_damage
from app.severity import calculate_severity
from app.priority import calculate_priority


st.set_page_config(
    page_title="Road Damage Detection",
    page_icon="🚧",
    layout="wide"
)

st.title("🚧 AI-Powered Road Damage Detection")
st.write(
    "Detect road damage and estimate maintenance priority "
    "using YOLO11n."
)

st.sidebar.header("Road Information")

road_importance = st.sidebar.slider(
    "Road Importance",
    min_value=1,
    max_value=5,
    value=3,
    help="1 = Local road, 5 = Critical/high-importance road"
)

uploaded_file = st.file_uploader(
    "Upload a road image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.subheader("Uploaded Road Image")
    st.image(image, use_container_width=True)

    if st.button("Analyze Road Damage", type="primary"):

        with st.spinner("Analyzing road image..."):

            detections, annotated_image = detect_road_damage(image)

            width, height = image.size

            severity_result = calculate_severity(
                detections,
                width,
                height
            )

            priority_result = calculate_priority(
                severity_result,
                road_importance
            )

        st.success("Analysis completed!")

        st.divider()

        st.subheader("Detection Results")

        col1, col2 = st.columns(2)

        with col1:
            st.image(
                annotated_image,
                caption="Detected Road Damage",
                use_container_width=True
            )

        with col2:

            st.metric(
                "Total Detections",
                len(detections)
            )

            st.metric(
                "Severity",
                severity_result["severity"]
            )

            st.metric(
                "Priority Score",
                f'{priority_result["priority_score"]}/100'
            )

            st.metric(
                "Maintenance Priority",
                priority_result["priority"]
            )

        st.divider()

        st.subheader("Individual Damage Details")

        if detections:

            st.dataframe(
                [
                    {
                        "Damage Type": d["class_name"],
                        "Confidence": f'{d["confidence"] * 100:.2f}%',
                        "Bounding Box": str(d["bbox"])
                    }
                    for d in detections
                ],
                use_container_width=True
            )

        else:
            st.info("No road damage detected.")

        st.subheader("Severity Assessment")

        st.write(
            f'**Damage Area:** '
            f'{severity_result["damage_percentage"]}%'
        )

        st.write(
            f'**Severity Reason:** '
            f'{severity_result["reason"]}'
        )

        st.subheader("Maintenance Recommendation")

        recommendations = {
            "Critical": "Immediate inspection and urgent repair recommended.",
            "High": "Schedule repair and prioritize maintenance.",
            "Medium": "Plan maintenance and monitor the affected road.",
            "Low": "Continue routine monitoring."
        }

        if not detections:
            st.info(
                "No damage was detected. This does not guarantee "
                "that the road is damage-free."
            )
        else:
            st.write(
                recommendations.get(
                    priority_result["priority"],
                    "Further inspection recommended."
                )
            )

        st.caption(
            "Severity and maintenance priority are heuristic estimates, "
            "not certified engineering assessments."
        )
