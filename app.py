import streamlit as st
import joblib 
import numpy as np
st.set_page_config(page_title="salary prediction",layout="centered")
model=joblib.load("salary_training_model.pkl")
st.title("Salary prediction app")
st.write("Prdict salary based on years of prefessional experience")
st.sidebar.header("Emploayee Information")
exp=st.sidebar.number_input("Years of Expereince",min_value=20,max_value=60,step=1)
if st.button("Predict Salary"):
    input=np.array([[exp]])
    pred=model.predict(input)
    # to display result
    st.success(f"Predicted salary={pred}")
