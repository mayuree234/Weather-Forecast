import requests

API_KEY = "71fb093629784f27881132451261205"

def get_weather(city):

    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

    try:

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            weather_data = {
                "Temperature": data['current']['temp_c'],
                "Humidity": data['current']['humidity'],
                "Pressure": data['current']['pressure_mb']
            }

            return weather_data

        else:
            print(response.text)
            return None

    except Exception as e:
        print(e)
        return None