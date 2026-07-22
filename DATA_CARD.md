# Data Card

## Dataset Name
Credit Card Fraud Detection

## Dataset Source
Publicly available credit card transaction dataset for fraud detection research.

## Problem Type
Binary Classification

## Target Variable
**Class**
- 0 = Normal Transaction
- 1 = Fraudulent Transaction

## Number of Records
284,807

## Number of Features
30 Input Features + 1 Target

## Data Description
The dataset contains anonymized credit card transaction records. Features include transaction time, amount, and transformed variables (V1–V28) generated using PCA to protect sensitive information.

## Missing Values
No missing values.

## Duplicate Records
Duplicate records were identified and removed before model training.

## Data Preprocessing
- Duplicate removal
- Feature scaling using StandardScaler
- Train-test split
- Stratified sampling

## Data Usage
The dataset is used only for educational and machine learning research purposes.

## Limitations
- Features are anonymized.
- Highly imbalanced dataset.
- Does not represent all real-world financial systems.