from pipeline.extract import extract_weather_data
from pipeline.transform import (
    transform_current_weather,
    transform_hourly_weather
)
from pipeline.load import load_weather_data


def main():

    current_weather, hourly_weather = extract_weather_data()

    transformed_current_weather = transform_current_weather(current_weather)
    transformed_hourly_weather = transform_hourly_weather(hourly_weather)

    load_weather_data(
        transformed_current_weather,
        transformed_hourly_weather
    )


if __name__ == "__main__":
    main()
