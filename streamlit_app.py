import os
import requests
import streamlit as st


DEFAULT_API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Bank Churn Predictor", page_icon="🏦", layout="centered")
st.title("Bank Churn Prediction")
st.caption("Test the FastAPI model endpoint from a simple UI.")

api_url = st.text_input("API base URL", value=DEFAULT_API_URL)

with st.form("prediction_form"):
    credit_score = st.number_input("CreditScore", min_value=300, max_value=850, value=650)
    age = st.number_input("Age", min_value=18, max_value=100, value=35)
    tenure = st.number_input("Tenure", min_value=0, max_value=10, value=5)
    balance = st.number_input("Balance", min_value=0.0, value=50000.0, step=1000.0)
    num_products = st.number_input("NumOfProducts", min_value=1, max_value=4, value=2)
    has_card = st.selectbox("HasCrCard", options=[0, 1], index=1)
    is_active = st.selectbox("IsActiveMember", options=[0, 1], index=1)
    salary = st.number_input("EstimatedSalary", min_value=0.0, value=75000.0, step=1000.0)
    geo_germany = st.selectbox("Geography_Germany", options=[0, 1], index=0)
    geo_spain = st.selectbox("Geography_Spain", options=[0, 1], index=1)

    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "CreditScore": credit_score,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": num_products,
        "HasCrCard": has_card,
        "IsActiveMember": is_active,
        "EstimatedSalary": salary,
        "Geography_Germany": geo_germany,
        "Geography_Spain": geo_spain
    }

    try:
        response = requests.post(f"{api_url}/predict", json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        st.success("Prediction received")
        st.json(data)
    except requests.RequestException as exc:
        st.error(f"Request failed: {exc}")
