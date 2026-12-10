
import streamlit as st
import pandas as pd
import joblib


model = joblib.load('customer_model.pkl')


st.title("Customer Spending Category Prediction")

st.write("Enter Customer Details")

income = st.number_input(
    "Annual Income (₹ Lakhs)",
    min_value=0.0,
    value=8.0
)

score = st.number_input(
    "Spending Score",
    min_value=0.0,
    max_value=100.0,
    value=52.0
)


if st.button("Predict Category"):

    new_customer = pd.DataFrame(
        [[income, score]],
        columns=['Annual Income', 'Spending Score']
    )

    
    prediction = model.predict(new_customer)

    
    st.success(
        "Customer Spending Category: " + prediction[0]
    )
