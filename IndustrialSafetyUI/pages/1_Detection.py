import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
import time

# ---------- EMAIL ----------
import smtplib
from email.mime.text import MIMEText

def send_email_alert(message):
    sender = "mi5437@srmist.edu.in"              # your Gmail
    receiver = "ds7178@srmist.edu.in"          # can be your or friend's email
    password = "ckdl ghqe mflx zavf"             # your app password

    msg = MIMEText(f"""
Industrial Safety Alert

Violation Detected:
{message}

Time: {time.strftime("%H:%M:%S")}

This is an automated alert from PPE Monitoring System.
""")

    msg["Subject"] = "⚠ PPE Safety Alert"
    msg["From"] = sender
    msg["To"] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
    except Exception as e:
        st.error("Email failed")

# ---------- LOAD MODEL ----------
model = YOLO("best.pt")

st.title("🛡 PPE Detection System")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

col1, col2 = st.columns([3,1])

# ---------- SESSION ----------
if "violations" not in st.session_state:
    st.session_state.violations = []

if "total_checks" not in st.session_state:
    st.session_state.total_checks = 0

if uploaded_file:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    frame = cv2.imdecode(file_bytes, 1)

    results = model(frame)[0]

    helmet_detected = False
    mask_detected = False
    alerts = []

    for box in results.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        label = model.names[cls].lower()

        if conf < 0.6:
            continue

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # -------- DETECTION IMPROVEMENT --------
        if "helmet" in label and conf > 0.65:
            helmet_detected = True

        if "mask" in label and conf > 0.65:
            mask_detected = True

        color = (0,255,0)
        if "no" in label:
            color = (0,0,255)

        cv2.rectangle(frame,(x1,y1),(x2,y2),color,2)
        cv2.putText(frame,f"{label} {conf:.2f}",(x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,color,2)

    # ---------- ALERT LOGIC ----------
    st.session_state.total_checks += 1

    if not helmet_detected:
        alerts.append("⚠ No Helmet Detected")

    if not mask_detected:
        alerts.append("⚠ No Mask Detected")

    # ---------- DISPLAY ----------
    with col1:
        st.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), caption="Detection Output")

    with col2:
        st.subheader("🚨 Alerts")

        if alerts:
            for alert in alerts:
                st.error(alert)

                # Save to dashboard
                st.session_state.violations.append({
                    "time": time.strftime("%H:%M:%S"),
                    "type": alert
                })

                # Send email
                send_email_alert(alert)

            st.warning("📩 Alert sent via Email (SNS Simulation)")

        else:
            st.success("✅ All PPE Detected")

else:
    st.info("Upload an image to start detection")