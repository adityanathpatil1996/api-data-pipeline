from config.weather_client import get_client


def fetch_weather():

    client = get_client()

    url = "https://api.open-meteo.com/v1/forecast"

    parameters = {
        "latitude": 51.5072,
        "longitude": -0.1276,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "precipitation",
            "rain",
            "weather_code",
            "wind_speed_10m",
            "wind_direction_10m"
        ],
        "hourly": [
            "temperature_2m",
            "apparent_temperature",
            "relative_humidity_2m",
            "precipitation",
            "rain",
            "weather_code",
            "wind_speed_10m",
            "wind_direction_10m"
        ],
        "timezone": "Europe/London"
    }

    response = client.get(url, params=parameters)
    response.raise_for_status()

    return response.json()
