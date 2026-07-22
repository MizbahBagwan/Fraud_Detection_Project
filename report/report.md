# 💳 AI-Based Suspicious Transaction Triage System

## 📌 Project Overview

The AI-Based Suspicious Transaction Triage System is a Machine Learning application that identifies potentially fraudulent financial transactions. The system predicts whether a transaction is **Normal** or **Fraudulent** using a trained Random Forest model and displays the fraud probability, confidence score, and risk level through an interactive Streamlit dashboard.

---

# 🎯 Objectives

- Detect suspicious financial transactions.
- Assist fraud analysts in prioritizing risky transactions.
- Reduce manual investigation time.
- Provide fraud probability and confidence score.
- Present results in an easy-to-use dashboard.

---

# 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib

---

# 📂 Project Structure

```
Fraud_Detection_Project/
│
├── app/
│   └── app.py
│
├── models/
│   ├── fraud_model.pkl
│   └── scaler.pkl
│
├── notebook/
│   └── Fraud_Detection.ipynb
│
├── requirements.txt
│
└── README.md
```

---

# 📊 Machine Learning Model

Algorithm Used:

- Random Forest Classifier

Feature Scaling:

- StandardScaler

Target Variable:

- 0 → Normal Transaction
- 1 → Fraud Transaction

---

# ⚙ Workflow

1. User enters transaction details.
2. Input features are standardized.
3. Random Forest predicts the transaction class.
4. Fraud probability is calculated.
5. Confidence score is displayed.
6. Risk level is determined.
7. Results are shown on the dashboard.

---

# 📈 Dashboard Features

- Transaction Input Form
- Fraud Probability
- Confidence Score
- Risk Level
- Prediction Status
- Model Performance Metrics
- About Project Section

---

# 📊 Risk Levels

| Fraud Probability | Risk Level |
|-------------------|------------|
| 0% – 29% | 🟢 Low |
| 30% – 69% | 🟡 Medium |
| 70% – 100% | 🔴 High |

---

# 📋 Sample Output

Fraud Probability

21%

Confidence

79%

Risk Level

LOW

Prediction

Normal Transaction

---

# 📊 Model Performance

| Metric | Score |
|---------|------:|
| Accuracy | 99.95% |
| Precision | 92% |
| Recall | 84% |
| F1 Score | 88% |

---

# ✅ Advantages

- Fast fraud detection
- User-friendly interface
- Real-time prediction
- Easy deployment
- Supports fraud investigation

---

# ⚠ Limitations

- Prediction depends on the quality of the training data.
- Fraud patterns may change over time.
- Requires periodic model retraining.

---

# 🚀 Future Enhancements

- Deep Learning Models
- XGBoost Comparison
- Live Banking API Integration
- Prediction History
- PDF Report Generation
- Email Alerts
- Admin Dashboard
- Database Integration
- User Authentication

---

# 👩‍💻 Developer

**Mizba Bagwan**

Final Year Machine Learning Project

---

# 📜 Conclusion

The AI-Based Suspicious Transaction Triage System demonstrates how Machine Learning can support financial fraud detection by providing quick predictions, fraud probabilities, confidence scores, and risk categorization. The project offers an intuitive dashboard and can be extended with additional data sources and deployment features for real-world applications.