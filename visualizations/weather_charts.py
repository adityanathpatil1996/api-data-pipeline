import matplotlib.pyplot as pyplot
from analysis.weather_analysis import get_hourly_weather


def create_temperature_chart(hourly_weather_dataframe):

    pyplot.figure(figsize=(12, 6))

    pyplot.plot(
        hourly_weather_dataframe["forecast_time"],
        hourly_weather_dataframe["temperature"],
        label="Temperature"
    )

    pyplot.plot(
        hourly_weather_dataframe["forecast_time"],
        hourly_weather_dataframe["apparent_temperature"],
        label="Apparent Temperature"
    )

    pyplot.title("London Hourly Temperature Forecast")
    pyplot.xlabel("Forecast Time")
    pyplot.ylabel("Temperature (°C)")
    pyplot.legend()
    pyplot.xticks(rotation=45)
    pyplot.tight_layout()

    pyplot.savefig("visualizations/temperature_chart.png")
    pyplot.close()


def create_daily_temperature_chart(hourly_weather_dataframe):

    daily_temperature_dataframe = (
        hourly_weather_dataframe
        .groupby(hourly_weather_dataframe["forecast_time"].dt.date)
        ["temperature"]
        .agg(["mean", "min", "max"])
    )

    daily_temperature_dataframe.columns = [
        "Average",
        "Minimum",
        "Maximum"
    ]

    daily_temperature_dataframe.plot(
        kind="bar",
        figsize=(12, 6)
    )

    pyplot.title("London Daily Temperature Forecast")
    pyplot.xlabel("Date")
    pyplot.ylabel("Temperature (°C)")
    pyplot.xticks(rotation=45)
    pyplot.tight_layout()

    pyplot.savefig("visualizations/daily_temperature_chart.png")
    pyplot.close()


def create_rainfall_chart(hourly_weather_dataframe):

    pyplot.figure(figsize=(12, 6))

    pyplot.bar(
        hourly_weather_dataframe["forecast_time"],
        hourly_weather_dataframe["precipitation"]
    )

    pyplot.title("London Hourly Precipitation Forecast")
    pyplot.xlabel("Forecast Time")
    pyplot.ylabel("Precipitation (mm)")
    pyplot.xticks(rotation=45)
    pyplot.tight_layout()

    pyplot.savefig("visualizations/rainfall_chart.png")
    pyplot.close()


def create_weather_conditions_chart(hourly_weather_dataframe):

    weather_condition_frequency = (
        hourly_weather_dataframe["weather_description"]
        .value_counts()
    )

    pyplot.figure(figsize=(10, 6))

    pyplot.bar(
        weather_condition_frequency.index,
        weather_condition_frequency.values
    )

    pyplot.title("London Weather Condition Frequency")
    pyplot.xlabel("Weather Condition")
    pyplot.ylabel("Number of Hours")
    pyplot.xticks(rotation=45)
    pyplot.tight_layout()

    pyplot.savefig("visualizations/weather_conditions_chart.png")
    pyplot.close()


def main():

    hourly_weather_dataframe = get_hourly_weather()

    hourly_weather_dataframe["forecast_time"] = (
        __import__("pandas").to_datetime(
            hourly_weather_dataframe["forecast_time"]
        )
    )

    create_temperature_chart(hourly_weather_dataframe)
    create_daily_temperature_chart(hourly_weather_dataframe)
    create_rainfall_chart(hourly_weather_dataframe)
    create_weather_conditions_chart(hourly_weather_dataframe)

    print("All weather charts created successfully.")


if __name__ == "__main__":
    main()
