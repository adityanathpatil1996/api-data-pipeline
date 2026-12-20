from config.weather_codes import WEATHER_CODE_DESCRIPTIONS


def validate_weather_fields(weather_data, required_fields):

    for field in required_fields:

        if field not in weather_data:
            raise ValueError(f"Missing weather field: {field}")


def transform_current_weather(current_weather):

    required_fields = [
        "time",
        "interval",
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "precipitation",
        "rain",
        "weather_code",
        "wind_speed_10m",
        "wind_direction_10m"
    ]

    validate_weather_fields(current_weather, required_fields)

    weather_code = current_weather["weather_code"]

    if weather_code not in WEATHER_CODE_DESCRIPTIONS:
        raise ValueError(f"Unknown weather code: {weather_code}")

    return {
        "time": current_weather["time"],
        "interval": current_weather["interval"],
        "temperature_2m": current_weather["temperature_2m"],
        "relative_humidity_2m": current_weather["relative_humidity_2m"],
        "apparent_temperature": current_weather["apparent_temperature"],
        "precipitation": current_weather["precipitation"],
        "rain": current_weather["rain"],
        "weather_code": weather_code,
        "weather_description": WEATHER_CODE_DESCRIPTIONS[weather_code],
        "wind_speed_10m": current_weather["wind_speed_10m"],
        "wind_direction_10m": current_weather["wind_direction_10m"]
    }


def transform_hourly_weather(hourly_weather):

    required_fields = [
        "time",
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "precipitation",
        "rain",
        "weather_code",
        "wind_speed_10m",
        "wind_direction_10m"
    ]

    validate_weather_fields(hourly_weather, required_fields)

    transformed_weather = []

    for index in range(len(hourly_weather["time"])):

        weather_code = hourly_weather["weather_code"][index]

        if weather_code not in WEATHER_CODE_DESCRIPTIONS:
            raise ValueError(f"Unknown weather code: {weather_code}")

        weather_record = {
            "time": hourly_weather["time"][index],
            "temperature_2m": hourly_weather["temperature_2m"][index],
            "relative_humidity_2m": hourly_weather["relative_humidity_2m"][index],
            "apparent_temperature": hourly_weather["apparent_temperature"][index],
            "precipitation": hourly_weather["precipitation"][index],
            "rain": hourly_weather["rain"][index],
            "weather_code": weather_code,
            "weather_description": WEATHER_CODE_DESCRIPTIONS[weather_code],
            "wind_speed_10m": hourly_weather["wind_speed_10m"][index],
            "wind_direction_10m": hourly_weather["wind_direction_10m"][index]
        }

        transformed_weather.append(weather_record)

    return transformed_weather
