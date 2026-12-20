
from datetime import datetime
from zoneinfo import ZoneInfo

from database.connection import get_database_session
from database.models import CurrentWeather, HourlyWeather


LOCATION = "London"
LATITUDE = 51.5072
LONGITUDE = -0.1276
TIMEZONE = ZoneInfo("Europe/London")


def load_weather_data(current_weather, hourly_weather):

    database_session = get_database_session()

    try:

        fetched_at = datetime.now(TIMEZONE)

        current_weather_record = CurrentWeather(
            location=LOCATION,
            latitude=LATITUDE,
            longitude=LONGITUDE,
            weather_time=datetime.fromisoformat(current_weather["time"]),
            fetched_at=fetched_at,
            interval=current_weather["interval"],
            temperature=current_weather["temperature_2m"],
            relative_humidity=current_weather["relative_humidity_2m"],
            apparent_temperature=current_weather["apparent_temperature"],
            precipitation=current_weather["precipitation"],
            rain=current_weather["rain"],
            weather_code=current_weather["weather_code"],
            weather_description=current_weather["weather_description"],
            wind_speed=current_weather["wind_speed_10m"],
            wind_direction=current_weather["wind_direction_10m"]
        )

        database_session.add(current_weather_record)

        hourly_weather_records = []

        for hourly_record in hourly_weather:

            weather_record = HourlyWeather(
                location=LOCATION,
                latitude=LATITUDE,
                longitude=LONGITUDE,
                forecast_time=datetime.fromisoformat(hourly_record["time"]),
                fetched_at=fetched_at,
                temperature=hourly_record["temperature_2m"],
                relative_humidity=hourly_record["relative_humidity_2m"],
                apparent_temperature=hourly_record["apparent_temperature"],
                precipitation=hourly_record["precipitation"],
                rain=hourly_record["rain"],
                weather_code=hourly_record["weather_code"],
                weather_description=hourly_record["weather_description"],
                wind_speed=hourly_record["wind_speed_10m"],
                wind_direction=hourly_record["wind_direction_10m"]
            )

            hourly_weather_records.append(weather_record)

        database_session.add_all(hourly_weather_records)

        database_session.commit()

        print("Weather data loaded successfully.")
        print("Current weather records inserted: 1")
        print(
            f"Hourly weather records inserted: {len(hourly_weather_records)}")

    except Exception:

        database_session.rollback()
        raise

    finally:

        database_session.close()
