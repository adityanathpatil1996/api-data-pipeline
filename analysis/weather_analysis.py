
import pandas

from database.connection import engine


def get_current_weather():

    query = "SELECT * FROM current_weather"

    current_weather_dataframe = pandas.read_sql(query, engine)

    return current_weather_dataframe


def get_hourly_weather():

    query = "SELECT * FROM hourly_weather"

    hourly_weather_dataframe = pandas.read_sql(query, engine)

    return hourly_weather_dataframe


def analyse_temperature(hourly_weather_dataframe):

    print("\nTEMPERATURE ANALYSIS")

    print("Average temperature:",
          hourly_weather_dataframe["temperature"].mean())

    print("Minimum temperature:",
          hourly_weather_dataframe["temperature"].min())

    print("Maximum temperature:",
          hourly_weather_dataframe["temperature"].max())

    print("Average apparent temperature:",
          hourly_weather_dataframe["apparent_temperature"].mean())


def analyse_humidity(hourly_weather_dataframe):

    print("\nHUMIDITY ANALYSIS")

    print("Average humidity:",
          hourly_weather_dataframe["relative_humidity"].mean())

    print("Minimum humidity:",
          hourly_weather_dataframe["relative_humidity"].min())

    print("Maximum humidity:",
          hourly_weather_dataframe["relative_humidity"].max())


def analyse_rainfall(hourly_weather_dataframe):

    print("\nRAINFALL ANALYSIS")

    print("Total precipitation:",
          hourly_weather_dataframe["precipitation"].sum())

    print("Total rain:",
          hourly_weather_dataframe["rain"].sum())

    print("Average precipitation:",
          hourly_weather_dataframe["precipitation"].mean())

    print("Hours with rain:",
          (hourly_weather_dataframe["rain"] > 0).sum())


def analyse_wind(hourly_weather_dataframe):

    print("\nWIND ANALYSIS")

    print("Average wind speed:",
          hourly_weather_dataframe["wind_speed"].mean())

    print("Minimum wind speed:",
          hourly_weather_dataframe["wind_speed"].min())

    print("Maximum wind speed:",
          hourly_weather_dataframe["wind_speed"].max())


def analyse_weather_conditions(hourly_weather_dataframe):

    print("\nWEATHER CONDITION ANALYSIS")

    weather_condition_frequency = (
        hourly_weather_dataframe["weather_description"]
        .value_counts()
    )

    print(weather_condition_frequency)


def analyse_daily_temperature(hourly_weather_dataframe):

    print("\nDAILY TEMPERATURE ANALYSIS")

    hourly_weather_dataframe["forecast_time"] = pandas.to_datetime(
        hourly_weather_dataframe["forecast_time"]
    )

    daily_temperature = (
        hourly_weather_dataframe
        .groupby(hourly_weather_dataframe["forecast_time"].dt.date)
        ["temperature"]
        .agg(["mean", "min", "max"])
    )

    daily_temperature.columns = [
        "average_temperature",
        "minimum_temperature",
        "maximum_temperature"
    ]

    print(daily_temperature)


def main():

    current_weather_dataframe = get_current_weather()
    hourly_weather_dataframe = get_hourly_weather()

    print("\nCURRENT WEATHER")
    print(current_weather_dataframe.to_string(index=False))

    analyse_temperature(hourly_weather_dataframe)
    analyse_humidity(hourly_weather_dataframe)
    analyse_rainfall(hourly_weather_dataframe)
    analyse_wind(hourly_weather_dataframe)
    analyse_weather_conditions(hourly_weather_dataframe)
    analyse_daily_temperature(hourly_weather_dataframe)


if __name__ == "__main__":
    main()
