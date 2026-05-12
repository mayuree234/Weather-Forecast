import plotly.express as px
import pandas as pd

def plot_weather(data):

    df = pd.DataFrame({
        'Parameter': ['Temperature', 'Humidity', 'Pressure'],
        'Value': [
            data['Temperature'],
            data['Humidity'],
            data['Pressure']
        ]
    })

    fig = px.bar(df, x='Parameter', y='Value',
                 title='Weather Parameters')

    return fig