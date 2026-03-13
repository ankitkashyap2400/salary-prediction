import streamlit as st
import joblib
import numpy as np

model = joblib.load("salary_model.pkl")

st.title("Salary Prediction App")

years = st.number_input("Years at Company",0,40)
job_rate = st.number_input("Job Rate",1,5)
sick = st.number_input("Sick Leaves",0,50)
unpaid = st.number_input("Unpaid Leaves",0,50)
overtime = st.number_input("Overtime Hours",0,500)

gender = st.selectbox("Gender",["Male","Female"])

country = st.selectbox("Country",["Egypt","Saudi Arabia","United Arab Emirates","Syria","Lebanon"


])



gender = 1 if gender=="Male" else 0




if st.button("Predict Salary"):

    data = np.array([[years,job_rate,sick,unpaid,overtime,gender,0,0,0]])

    prediction = model.predict(data)

    st.success(f"Predicted Salary: ₹{prediction[0]:,.2f}")