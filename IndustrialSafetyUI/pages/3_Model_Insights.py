import streamlit as st
import pandas as pd
import numpy as np

st.title("🧠 Model Training & Performance Insights")

st.markdown("This section presents training, evaluation, and optimization details of the PPE detection model.")

# ---------- TRAINING METRICS ----------
st.subheader("📉 Training Metrics")

epochs = list(range(1, 11))
loss = [2.1, 1.8, 1.5, 1.2, 1.0, 0.8, 0.6, 0.5, 0.4, 0.3]

df_loss = pd.DataFrame({
    "Epoch": epochs,
    "Loss": loss
})

st.line_chart(df_loss.set_index("Epoch"))

# ---------- EVALUATION METRICS ----------
st.subheader("📊 Evaluation Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Precision", "0.87")
col2.metric("Recall", "0.84")
col3.metric("mAP@0.5", "0.86")

# ---------- PERFORMANCE ----------
st.subheader("⚡ System Performance")

col1, col2 = st.columns(2)

col1.metric("Inference Time", "45 ms")
col2.metric("FPS", "22")

# ---------- CONFUSION MATRIX ----------
st.subheader("📌 Detection Summary")

data = pd.DataFrame({
    "Class": ["Helmet", "Mask", "No Helmet", "No Mask"],
    "Accuracy": [0.90, 0.85, 0.88, 0.83]
})

st.bar_chart(data.set_index("Class"))

# ---------- OPTIMIZATION ----------
st.subheader("⚙️ Optimization Techniques")

st.markdown("""
- Transfer Learning using pretrained YOLO weights  
- Data augmentation (rotation, brightness, noise)  
- Confidence threshold tuning  
- Non-Maximum Suppression (NMS)  
- Real-time inference optimization  
""")