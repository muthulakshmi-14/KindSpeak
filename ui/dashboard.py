import streamlit as st
from src.infer import CyberBullyingDetector

detector = CyberBullyingDetector()

st.title("KINDSPEAK – Cyberbullying Detection Tool")
text = st.text_area("Enter a message:")
if st.button("Analyze"):
    if text.strip():
        result = detector.predict(text)
        st.success(f"Prediction: {result}")
    else:
        st.warning("Please enter text to analyze.")
