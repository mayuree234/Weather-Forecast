import streamlit as st
import pandas as pd

from utils.weather_api import get_weather
from utils.prediction import predict_rainfall
from utils.visualization import plot_weather

st.title("Real-Time Weather Forecasting System")

city = st.text_input("Enter City Name")

if st.button("Get Weather Forecast"):

    data = get_weather(city)

    if data:

        st.subheader("Current Weather")

        st.write(data)

        prediction = predict_rainfall(data)

        st.subheader("Rainfall Prediction")

        st.success(prediction)

        fig = plot_weather(data)

        st.plotly_chart(fig)

    else:
        st.error("City not found")