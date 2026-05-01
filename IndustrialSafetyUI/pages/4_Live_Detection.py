import streamlit as st
import cv2
from ultralytics import YOLO
import numpy as np

model = YOLO("best.pt")

st.title("🎥 Real-Time PPE Detection")

run = st.checkbox("Start Camera")

frame_window = st.image([])

cap = None

if run:
    cap = cv2.VideoCapture(0)

while run:
    ret, frame = cap.read()

    if not ret:
        st.error("Camera not working")
        break

    results = model(frame)[0]

    helmet_detected = False
    mask_detected = False

    for box in results.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        label = model.names[cls].lower()

        if conf < 0.6:
            continue

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        if "helmet" in label and conf > 0.65:
            helmet_detected = True

        if "mask" in label and conf > 0.65:
            mask_detected = True

        color = (0,255,0)
        if "no" in label:
            color = (0,0,255)

        cv2.rectangle(frame,(x1,y1),(x2,y2),color,2)
        cv2.putText(frame,label,(x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,color,2)

    # Alerts
    if not helmet_detected and not mask_detected:
        st.warning("⚠ PPE Detection Uncertain")
    elif not helmet_detected:
        st.error("⚠ No Helmet")
    elif not mask_detected:
        st.error("⚠ No Mask")
    else:
        st.success("✅ Safe")

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_window.image(frame)

cap.release()