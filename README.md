# AI-Based Suspicious Transaction Triage System

## Overview

The AI-Based Suspicious Transaction Triage System is a machine learning project developed to identify potentially fraudulent financial transactions. The system helps fraud analysts prioritize suspicious transactions for investigation, reducing financial losses and improving operational efficiency.

---

## Problem Statement

Financial institutions process thousands of transactions every day. Manual review of every transaction is impossible. This project predicts whether a transaction is fraudulent using machine learning techniques based only on information available at decision time.

---

## Dataset

- **Dataset:** Credit Card Fraud Detection
- **Task:** Binary Classification
- **Target Variable:** Class
  - 0 = Normal Transaction
  - 1 = Fraudulent Transaction

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit

---

## Machine Learning Workflow

- Data Loading
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Scaling
- Train-Test Split
- Model Training
- Model Comparison
- Cross Validation
- Hyperparameter Tuning
- Model Evaluation
- Model Saving
- Streamlit Deployment

---

## Project Structure

```
FraudTransactionTriage/
│
├── app/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── notebooks/
├── reports/
├── README.md
├── DATA_CARD.md
├── MODEL_CARD.md
├── EDA_FINDINGS.md
├── requirements.txt
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app/app.py
```

---

## Results

The project compares multiple machine learning models and selects the best-performing model based on evaluation metrics such as Precision, Recall, F1-Score, and ROC-AUC.

---

## Author

**Mizba Bagwan**

Machine Learning Project – Week 7 Real-World Machine Learning Evaluation