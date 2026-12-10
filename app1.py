
import streamlit as st
import pandas as pd
import joblib


model = joblib.load('loan_model(4).pkl')


st.title("Loan Approval Prediction System")

st.write("Enter Applicant Details")


income = st.number_input(
    "Applicant Income (₹'000/month)", min_value=0
)

credit = st.number_input(
    "Credit Score", min_value=0
)

loan = st.number_input(
    "Loan Amount (₹'000)", min_value=0
)

experience = st.number_input(
    "Employment Years", min_value=0
)

if st.button("Predict Loan Status"):

    new_data = pd.DataFrame(
        [[income, credit, loan, experience]],
        columns=[
            'Applicant Income',
            'Credit Score',
            'Loan Amount',
            'Employment Years'
        ]
    )

    prediction = model.predict(new_data)

    if prediction[0] == "Approved":
        st.success("Loan Approved!")
    else:
        st.error("Loan Rejected!")
