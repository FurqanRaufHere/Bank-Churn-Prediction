import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Bank Churn Predictor",
    page_icon="🏦",
    layout="centered"
)

# Title
st.title("Bank Churn Prediction App")
st.write("Fill in the customer details below to predict whether they will churn or not.")
st.divider()

# Input form
col1, col2 = st.columns(2)

with col1:
    credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=650)
    geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", min_value=18, max_value=92, value=40)
    tenure = st.slider("Tenure (years)", min_value=0, max_value=10, value=5)

with col2:
    balance = st.number_input("Balance ($)", min_value=0.0, value=50000.0, step=1000.0)
    num_products = st.selectbox("Number of Products", [1, 2, 3, 4])
    has_cr_card = st.selectbox("Has Credit Card?", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    is_active = st.selectbox("Is Active Member?", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=60000.0, step=1000.0)

st.divider()

# Predict button
if st.button("Predict Churn", use_container_width=True):
    # Build payload
    payload = {
        "CreditScore": credit_score,
        "Geography": geography,
        "Gender": gender,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": num_products,
        "HasCrCard": has_cr_card,
        "IsActiveMember": is_active,
        "EstimatedSalary": salary
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()

        st.divider()

        # Display result
        if result["churn"] == 1:
            st.error(f"⚠️ This customer is likely to **CHURN**")
        else:
            st.success(f"✅ This customer is likely to **STAY**")

        # Show probability and details
        col3, col4 = st.columns(2)
        with col3:
            st.metric(label="Churn Prediction", value=result["result"])
        with col4:
            st.metric(label="Churn Probability", value=result["churn_probability"])

    except Exception as e:
        st.error(f"❌ Could not connect to backend. Make sure it is running!\nError: {e}")