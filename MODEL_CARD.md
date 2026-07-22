# Model Card

## Model Name
Random Forest Classifier

## Project
AI-Based Suspicious Transaction Triage System

## Problem Type
Binary Classification

## Purpose
The model predicts whether a financial transaction is potentially fraudulent, helping analysts prioritize transactions for investigation.

## Input Features
- Time
- Amount
- V1 to V28 (Anonymized Features)

## Target Variable
**Class**
- 0 = Normal Transaction
- 1 = Fraudulent Transaction

## Training Method
- Train-Test Split (80:20)
- Stratified Sampling
- StandardScaler
- Cross Validation
- Hyperparameter Tuning

## Evaluation Metrics
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

## Limitations
- Performance depends on the quality of the training data.
- The dataset is highly imbalanced.
- Predictions should support human analysts, not replace them.

## Ethical Considerations
The model is intended to assist fraud analysts in prioritizing investigations. Final decisions should always involve human review to reduce the risk of incorrect actions.

## Deployment
The trained model is deployed using Streamlit for real-time prediction.