import os
import joblib
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import matplotlib.pyplot as plt


st.markdown("""
<div class="main-title">
🏦 AI-Based Suspicious Transaction Triage System
</div>

<div class="sub-title">
Secure Banking • AI Fraud Detection • Real-Time Risk Analysis
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* FULL DARK BACKGROUND */
[data-testid="stAppViewContainer"] {
    background: #0b1220;
    color:white;
}


/* MAIN CONTENT */
.block-container {
    padding-top:2rem;
}


/* Header Hide */
[data-testid="stHeader"] {
    background: transparent;
}


/* TITLE */
.main-title{

    text-align:center;
    font-size:42px;
    font-weight:800;
    color:#00d4ff;

}


.sub-title{

    text-align:center;
    font-size:18px;
    color:#b8c7d9;
    margin-bottom:35px;

}



/* METRIC CARDS */

[data-testid="stMetric"]{

    background:#111c33;

    padding:20px;

    border-radius:18px;

    border:1px solid #243b64;

    box-shadow:
    0px 8px 25px rgba(0,0,0,0.5);

}



/* Metric Text */

[data-testid="stMetricLabel"]{

    color:#9fb3c8;

}


[data-testid="stMetricValue"]{

    color:#00d4ff;

}



/* BUTTON */

.stButton button{

    width:100%;

    height:55px;

    background:#0066ff;

    color:white;

    border-radius:14px;

    font-size:20px;

    font-weight:bold;

    border:none;

}


.stButton button:hover{

    background:#00aaff;

    color:white;

}



/* SIDEBAR */

[data-testid="stSidebar"]{

    background:#07101f;

}


[data-testid="stSidebar"] *{

    color:white;

}



/* EXPANDER */

.streamlit-expanderHeader{

    background:#111c33;

    color:white;

    border-radius:15px;

}



/* SUCCESS BOX */

div[data-testid="stAlert"]{

    background:#111c33;

    border-radius:15px;

}



/* FOOTER */

footer{

    visibility:hidden;

}


</style>
""",
unsafe_allow_html=True)


# ============================
# Sidebar
# ============================
st.sidebar.title("💳 Fraud Detection Dashboard")

st.sidebar.markdown("---")

st.sidebar.success("🤖 Model : Random Forest")

st.sidebar.info("""
### 📌 Project

AI-Based Suspicious Transaction Triage System

**Target**

- 0 → Normal
- 1 → Fraud
""")

st.sidebar.markdown("---")

st.sidebar.subheader("📊 Model Performance")

st.sidebar.metric("Accuracy", "99.95%")
st.sidebar.metric("Precision", "92%")
st.sidebar.metric("Recall", "84%")
st.sidebar.metric("F1 Score", "88%")

# ============================
# Load Model & Scaler
# ============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)
MODEL_DIR = os.path.join(PROJECT_DIR, "models")

model = joblib.load(os.path.join(MODEL_DIR, "fraud_model.pkl"))
scaler = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))

# ============================
# Main Title
# ============================

st.title("💳 AI-Based Suspicious Transaction Triage System")
st.write("Enter transaction details and click **Predict Transaction**.")

# ============================
# Basic Inputs
# ============================

col1, col2 = st.columns(2)

with col1:
    time = st.number_input(
        "Transaction Time",
        min_value=0.0,
        value=0.0
    )

with col2:
    amount = st.number_input(
        "Transaction Amount",
        min_value=0.0,
        value=100.0
    )

# ============================
# Advanced Features Toggle
# ============================

advanced_mode = st.toggle(
    "⚙️ Show Advanced Features",
    value=False
)

feature_values = [0.0] * 28

if advanced_mode:

    st.subheader("📊 PCA Features (V1 - V28)")

    cols = st.columns(4)

    for i in range(28):

        with cols[i % 4]:

            feature_values[i] = st.number_input(
                f"V{i+1}",
                value=0.0,
                format="%.6f",
                key=f"v{i+1}"
            )
# ============================
# Prediction
# ============================

if st.button(
    "🚀 Predict Transaction",
    use_container_width=True,
    type="primary"
):

    # Create DataFrame
    columns = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]

    input_df = pd.DataFrame(
        [[time] + feature_values + [amount]],
        columns=columns
    )

    # Scale input
    input_scaled = scaler.transform(input_df)

    # Prediction
    pred = model.predict(input_scaled)[0]
    prob = model.predict_proba(input_scaled)[0][1]

    confidence = max(prob, 1 - prob)


    st.markdown("---")
    st.subheader("📈 Prediction Result")

    st.metric(
        "Fraud Probability",
        f"{prob*100:.2f}%"
    )

    st.progress(float(prob))

    st.write(f"### Confidence : {confidence*100:.2f}%")

## ============================
    # Blue Fraud Risk Gauge
    # ============================

    fig, ax = plt.subplots(figsize=(5,3))

    risk = prob * 100

    ax.barh(
        ["Fraud Risk"],
        [risk],
        height=0.4
    )

    ax.set_xlim(0,100)

    ax.set_xlabel("Risk Percentage")

    ax.set_title(
        "🔵 Transaction Risk Gauge",
        fontsize=16,
        fontweight="bold"
    )

    ax.text(
        risk + 2,
        0,
        f"{risk:.1f}%",
        va="center",
        fontsize=14,
        fontweight="bold"
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)
    # ============================
    # Risk Level
    # ============================

    if prob > 0.5:

         st.error(
            f"""
🚨 FRAUD TRANSACTION DETECTED

Fraud Probability:
{prob*100:.2f}%

Action:
Verification Required
"""
        )

    else:

        st.success(
            f"""
✅ NORMAL TRANSACTION

Fraud Probability:
{prob*100:.2f}%

Status:
Transaction Safe
"""
        )


    # ============================
    # Final Prediction Message
    # ============================

    if pred == 1:

        st.error("🚨 Fraudulent Transaction Detected")

        st.warning(
            f"""
### Recommendation

**Fraud Probability:** {prob*100:.2f}%

- 🚫 Block Transaction
- 🔐 Send OTP Verification
- 👨‍💼 Manual Review Required
- 📧 Notify Fraud Team
"""
        )

    else:

        st.success("✅ Transaction Appears Normal")

        st.info(
            f"""
### Status

**Fraud Probability:** {prob*100:.2f}%

No immediate fraud risk detected.

✔ Transaction can be processed safely.
"""
        )


    # ==========================================================
    # Result Details
    # ==========================================================

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🤖 Model", "Random Forest")

    with col2:
        st.metric("🎯 Accuracy", "99.95%")

    with col3:
        st.metric("📊 Precision", "92%")

    with col4:
        st.metric("⚡ Recall", "84%")

    st.markdown("---")
# ==========================================================
# About Project
# ==========================================================

    with st.expander("ℹ️ About this Project"):

      st.markdown("""
### 💳 AI-Based Suspicious Transaction Triage System

This application uses a **Random Forest Machine Learning model**
to detect whether a financial transaction is **Normal** or **Fraudulent**.

### Workflow

1. User enters transaction details.
2. Input features are scaled using **StandardScaler**.
3. Random Forest predicts fraud probability.
4. Risk level is displayed.
5. Analysts can prioritize suspicious transactions.

### Technologies Used

- 🐍 Python
- 🎈 Streamlit
- 🤖 Scikit-Learn
- 🐼 Pandas
- 💾 Joblib
""")

    st.markdown("---")

# ==========================================================
# Model Performance Table
# ==========================================================

    performance = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ],
    "Score (%)": [
        99.95,
        92.00,
        84.00,
        88.00
    ]
})

    st.subheader("📊 Model Performance")

    st.dataframe(
    performance,
    use_container_width=True,
    hide_index=True
)

    st.markdown("---")

# ==========================================================
# Footer
# ==========================================================

    st.caption(
    "💳 AI-Based Suspicious Transaction Triage System | "
    "Developed by Mizba Bagwan | Final Year Machine Learning Project"
)





