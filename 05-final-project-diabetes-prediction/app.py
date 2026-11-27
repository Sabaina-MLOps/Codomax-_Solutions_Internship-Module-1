import pickle

import pandas as pd
import streamlit as st

st.title("Diabetes Risk Prediction (Educational Demo)")
st.warning(
    "This is a learning project trained on the Pima Indians dataset. "
    "It is NOT a clinical tool and must not be used for diagnosis."
)

with open("models/diabetes_model.pkl", "rb") as f:
    model = pickle.load(f)

pregnancies = st.number_input("Pregnancies", 0, 20, 1)
glucose = st.number_input("Glucose (mg/dL)", 40, 300, 110)
blood_pressure = st.number_input("Blood pressure (mm Hg)", 30, 200, 70)
skin_thickness = st.number_input("Skin thickness (mm)", 5, 100, 20)
insulin = st.number_input("Insulin (mu U/ml)", 10, 900, 80)
bmi = st.number_input("BMI", 10.0, 70.0, 28.0)
pedigree = st.number_input("Diabetes pedigree function", 0.05, 2.5, 0.4)
age = st.number_input("Age", 18, 100, 35)

if st.button("Predict"):
    row = pd.DataFrame([{
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": pedigree,
        "Age": age,
    }])
    probability = model.predict_proba(row)[0][1]
    st.write(f"Estimated probability of the positive class: **{probability:.1%}**")
