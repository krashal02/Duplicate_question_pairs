import streamlit as st
import helper
import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)

st.header("Duplicate Question Pairs")

q1 = st.text_input("Enter question 1")
q2 = st.text_input("Enter question 2")

if st.button("Find"):
    query = helper.query_point_creator(q1, q2)
    result = model.predict(query)[0]

    if result:
        st.success("Duplicate")
    else:
        st.error("Not Duplicate")