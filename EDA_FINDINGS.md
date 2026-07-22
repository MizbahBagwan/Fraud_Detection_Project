# Exploratory Data Analysis (EDA) Findings

## Dataset Overview
- The dataset contains 284,807 credit card transactions.
- It includes 30 input features and 1 target variable (`Class`).

## Missing Values
- No missing values were found.

## Duplicate Records
- Duplicate transactions were detected and removed before model training.

## Class Distribution
- The dataset is highly imbalanced.
- Normal transactions represent the majority of the data.
- Fraudulent transactions represent only a small percentage.

## Transaction Amount
- Most transactions involve small amounts.
- A few transactions have significantly higher values.

## Feature Correlation
- Some features show a stronger relationship with the target variable than others.
- Correlation analysis helped understand feature importance.

## Key Findings
- The dataset is clean after preprocessing.
- Class imbalance is the main challenge.
- Feature scaling improves model performance.
- Machine learning is suitable for fraud detection using this dataset.