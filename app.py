# import streamlit as st
# import pandas as pd
# import joblib
# \
# model = joblib.load("extra_trees_credit_model.pkl")
# encoders = {col : joblib.load(f"{col}_encoder.okl") for col in ["Sex", "Housing","Saving accounts","cheking account"]}
# st.title("credit application information to predct if the credit risk is good or bad")

# age = st.number_input("age", min_value = 18, max_value = 80, value = 30)
# sex = st.selctbox("Sex",["male","female"])
# job = st.number_input("job (0-3)",min_value = 0, max_value = 3, value = 1)
# housing = st.selectbox("Housing", ["own,rent","free"]) 
# saving_accounts = st.selectbox("Saving accounts", ["little","moderate","rich","quite rich"])
# checking_accounts = st.selectbox("Checking accounts", ["little","moderate","rich",])
# credit_amount = st.number_input("Credit amount", min_value = 100, max_value = 20000, value = 1000)
# duration = st.number_input("Duration (months)", min_value = 4, max_value = 72, value = 12)

# input_df = pd.DataFrame({
#     "age": [age],
#     "sex": [encoders["Sex"].transform([sex])[0]],
#     "job": [job],
#     "housing": [encoders["Housing"].transform([housing])[0]],
#     "saving_accounts": [encoders["Saving accounts"].transform([saving_accounts])[0]],
#     "checking_accounts": [encoders["cheking account"].transform([checking_accounts])[0]],
#     "credit_amount": [credit_amount],
#     "duration": [duration]  
# })
   
# if st.button("Predict Risk"):
#     pred = model.predict(input_df)[0]

#     if pred == 1:
#         st.success("The predicted credit risk is good.")
#     else:
#         st.error("The predicted credit risk is bad.")


import streamlit as st
import pandas as pd
import joblib

# ===============================
# Load Model
# ===============================
model = joblib.load("extra_trees_credit_model.pkl")

# ===============================
# Load Encoders
# ===============================
encoders = {
    "Sex": joblib.load("Sex_encoder.pkl"),
    "Housing": joblib.load("Housing_encoder.pkl"),
    "Saving accounts": joblib.load("Saving accounts_encoder.pkl"),
    "Checking account": joblib.load("Checking account_encoder.pkl")
}

# ===============================
# Streamlit UI
# ===============================
st.title("Credit Risk Prediction System")

st.write("Enter the applicant information below.")

# ===============================
# User Inputs
# ===============================

age = st.number_input(
    "Age",
    min_value=18,
    max_value=80,
    value=30
)

sex = st.selectbox(
    "Sex",
    ["male", "female"]
)

job = st.number_input(
    "Job (0-3)",
    min_value=0,
    max_value=3,
    value=1
)

housing = st.selectbox(
    "Housing",
    ["own", "rent", "free"]
)

saving_accounts = st.selectbox(
    "Saving Accounts",
    ["little", "moderate", "rich", "quite rich"]
)

checking_accounts = st.selectbox(
    "Checking Account",
    ["little", "moderate", "rich"]
)

credit_amount = st.number_input(
    "Credit Amount",
    min_value=100,
    value=1000
)

duration = st.number_input(
    "Duration (Months)",
    min_value=4,
    value=12
)

# ===============================
# Prediction
# ===============================

if st.button("Predict Risk"):

    input_df = pd.DataFrame({

        "Age": [age],
        "Sex": [encoders["Sex"].transform([sex])[0]],
        "Job": [job],
        "Housing": [encoders["Housing"].transform([housing])[0]],
        "Saving accounts": [
            encoders["Saving accounts"].transform([saving_accounts])[0]
        ],
        "Checking account": [
            encoders["Checking account"].transform([checking_accounts])[0]
        ],
        "Credit amount": [credit_amount],
        "Duration": [duration]

    })

    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.success("✅ Credit Risk: GOOD")
    else:
        st.error("❌ Credit Risk: BAD")