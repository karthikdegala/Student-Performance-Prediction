import streamlit as st
import pandas as pd
from model import train_model

st.set_page_config(page_title="Student Performance Prediction", page_icon="🎓")
st.title("🎓 Student Performance Prediction")
st.write("Enter a student's marks and attendance to estimate whether they may pass or fail.")

@st.cache_resource
def load_model():
    return train_model()

model, accuracy = load_model()
st.caption(f"Demo model test accuracy: {accuracy:.1%}")

marks = st.slider("Marks (0–100)", 0, 100, 65)
attendance = st.slider("Attendance percentage (0–100)", 0, 100, 75)

if st.button("Predict result"):
    prediction = model.predict(pd.DataFrame({
        "marks": [marks],
        "attendance_percentage": [attendance]
    }))[0]
    if prediction == "Pass":
        st.success("Predicted result: Pass")
    else:
        st.warning("Predicted result: Fail")

st.info("Educational demo only. The included dataset is synthetic, not real student data. Predictions are not guarantees.")
