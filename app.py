import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("rf_churn_model.pkl")

st.title("Spotify Churn Prediction Dashboard")

st.sidebar.header("User Input Features")

level = st.sidebar.selectbox("Subscription Level", ["Free", "Paid"])
total_songs = st.sidebar.slider("Total Songs Played", 0, 5000, 500)
total_sessions = st.sidebar.slider("Total Sessions", 1, 200, 20)
avg_session_length = st.sidebar.slider("Avg Session Length (mins)", 0.0, 60.0, 10.0)
days_inactive = st.sidebar.slider("Days Inactive", 0, 60, 5)

level_encoded = 1 if level == "Paid" else 0

input_data = pd.DataFrame([[
    level_encoded,
    total_songs,
    total_sessions,
    avg_session_length,
    days_inactive
]], columns=[
    "level",
    "total_songs",
    "total_sessions",
    "avg_session_length",
    "days_inactive"
])

prediction_prob = model.predict_proba(input_data)[0][1]

st.subheader("Predicted Churn Probability")
st.write(f"{prediction_prob:.2%}")

if prediction_prob > 0.5:
    st.error("High Churn Risk 🚨")
else:
    st.success("Low Churn Risk ✅")
