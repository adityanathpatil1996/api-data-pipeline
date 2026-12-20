from api.weather_api import fetch_weather


def extract_weather_data():

    weather_data = fetch_weather()

    current_weather = weather_data["current"]
    hourly_weather = weather_data["hourly"]

    return current_weather, hourly_weather
