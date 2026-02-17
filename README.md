# Spotify Churn Prediction Dashboard

This project builds an end-to-end churn prediction system using user engagement behavior from the Sparkify dataset.

## 🚀 Overview

- User-level feature engineering
- Logistic Regression model (AUC ~0.86)
- Random Forest model (AUC ~0.89)
- Interactive Streamlit dashboard
- Real-time churn probability simulation

## 📊 Key Insight

Days of inactivity is the strongest predictor of churn.

## 🛠 Tech Stack

- Python
- pandas
- scikit-learn
- Streamlit
- joblib

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python3 -m streamlit run app.py
