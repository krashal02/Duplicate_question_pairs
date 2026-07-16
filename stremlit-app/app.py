import streamlit as st
import helper
import pickle
import os

# ---------------- Page Config ---------------- #

st.set_page_config(
    page_title="Duplicate Question Pair Detector",
    page_icon="🤖",
    layout="centered"
)

# ---------------- Load Model ---------------- #

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)

# ---------------- UI ---------------- #

st.title("🤖 Duplicate Question Pair Detector")

st.markdown("""
Detect whether two questions have the **same semantic meaning** using a
Machine Learning model trained on the **Quora Question Pairs Dataset**.
""")

st.divider()

q1 = st.text_input(
    "Question 1",
    placeholder="Example: What is Machine Learning?"
)

q2 = st.text_input(
    "Question 2",
    placeholder="Example: Explain Machine Learning."
)

col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    predict = st.button("🔍 Predict", use_container_width=True)

# ---------------- Prediction ---------------- #

if predict:

    if not q1.strip() or not q2.strip():
        st.warning("⚠️ Please enter both questions.")
        st.stop()

    with st.spinner("Analyzing questions..."):

        query = helper.query_point_creator(q1, q2)

        prediction = model.predict(query)[0]

        probability = model.predict_proba(query)[0]

        confidence = probability[prediction] * 100

    st.divider()

    if prediction == 1:

        st.success("✅ These questions are likely **Duplicate**.")

    else:

        st.error("❌ These questions are **Not Duplicate**.")

    st.write(f"### Confidence: **{confidence:.2f}%**")

    st.progress(confidence / 100)

st.divider()

st.markdown(
    "<center>Developed by <b>Krashal Yaduvanshi</b> 🚀</center>",
    unsafe_allow_html=True
)