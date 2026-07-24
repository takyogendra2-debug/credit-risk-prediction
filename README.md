# Credit Risk Prediction System

A Machine Learning web application built with **Streamlit** that predicts whether a loan applicant has a **Good** or **Bad** credit risk based on demographic and financial information.

---

## Project Overview

This project helps financial institutions assess the creditworthiness of loan applicants using Machine Learning. The application accepts applicant details, processes the inputs using trained encoders, and predicts the credit risk using an **Extra Trees Classifier** model.

---

## Features

- Predicts Good or Bad Credit Risk
- Interactive Streamlit Web Interface
- Real-time Prediction
- Pre-trained Machine Learning Model
- Label Encoding for Categorical Features
- Easy-to-use Input Form

---

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib

---

## Machine Learning Model

**Algorithm Used**

- Extra Trees Classifier

The model is trained on the German Credit Dataset and predicts whether an applicant is likely to be a good or bad credit risk.

---

## Dataset

Dataset Used:

- German Credit Data

Input Features:

- Age
- Sex
- Job
- Housing
- Saving Accounts
- Checking Account
- Credit Amount
- Duration

Output:

- Good Credit Risk
- Bad Credit Risk

---

## Project Structure

```
credit-risk-prediction/
│
├── app.py
├── analysis_model.ipynb
├── german_credit_data.csv
├── extra_trees_credit_model.pkl
├── Sex_encoder.pkl
├── Housing_encoder.pkl
├── Saving accounts_encoder.pkl
├── Checking account_encoder.pkl
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/takyogendra2-debug/credit-risk-prediction.git
```

Move into the project folder

```bash
cd credit-risk-prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Sample Prediction

Enter the following information:

- Age
- Sex
- Job
- Housing
- Saving Accounts
- Checking Account
- Credit Amount
- Duration

Click **Predict Risk** to view the prediction.

---
## Application Screenshot

![Credit Risk Prediction System](Screenshot%20.png)
---

## Future Improvements

- Probability Score
- Feature Importance Visualization
- Model Comparison
- Loan Approval Recommendation
- Cloud Deployment

---

## Author

**Yogendra Tak**

LinkedIn:
https://www.linkedin.com/in/yogendra-tak/

GitHub:
https://github.com/takyogendra2-debug