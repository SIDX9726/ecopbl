import pickle
import streamlit as st

model = pickle.load(open("eco_model.pkl", "rb"))

st.title("CPI Inflation Predictor (India)")

brent_price = st.number_input("Enter Brent Oil Price (USD)")
exchange_rate = st.number_input("Enter INR/USD Exchange Rate")

if st.button("Predict CPI Inflation"):
    prediction = model.predict([[brent_price, exchange_rate]])[0]
    st.success(f"Predicted CPI Inflation (India): {prediction}")
