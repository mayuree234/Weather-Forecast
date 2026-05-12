import random

def predict_rainfall(data):

    humidity = data['Humidity']

    if humidity > 70:
        return "High Chance of Rainfall"

    else:
        return "Low Chance of Rainfall"