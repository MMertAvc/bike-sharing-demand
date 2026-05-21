
import streamlit as st
import joblib
import numpy as np

model = joblib.load('model.pkl')

st.title("Bike Sharing Demand Prediction")
st.write("Enter the following parameters to predict hourly bike rental count:")

season = st.selectbox("Season", [1, 2, 3, 4])
holiday = st.selectbox("Holiday", [0, 1])
workingday = st.selectbox("Working Day", [0, 1])
weather = st.selectbox("Weather", [1, 2, 3, 4])
temp = st.number_input("Temperature (°C)", value=20.0)
atemp = st.number_input("Feels-like Temperature (°C)", value=22.0)
humidity = st.number_input("Humidity (%)", value=60.0)
windspeed = st.number_input("Windspeed", value=10.0)
year = st.selectbox("Year", [2011, 2012])
month = st.slider("Month", 1, 12, 6)
day = st.slider("Day", 1, 31, 15)
hour = st.slider("Hour", 0, 23, 12)
weekday = st.slider("Weekday (0=Mon)", 0, 6, 2)

features = np.array([[season, holiday, workingday, weather, temp, atemp, humidity,
                      windspeed, year, month, day, hour, weekday]])

if st.button("Predict"):
    prediction = model.predict(features)[0]
    st.success(f"Predicted Hourly Rentals: {int(prediction)}")
