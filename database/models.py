
from sqlalchemy import (
    Integer,
    String,
    Float,
    Numeric,
    DateTime
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class CurrentWeather(Base):

    __tablename__ = "current_weather"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True)

    location: Mapped[str] = mapped_column(String(100))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6))
    longitude: Mapped[float] = mapped_column(Numeric(9, 6))

    weather_time: Mapped[DateTime] = mapped_column(DateTime)
    fetched_at: Mapped[DateTime] = mapped_column(DateTime)

    interval: Mapped[int] = mapped_column(Integer)

    temperature: Mapped[float] = mapped_column(Float)
    relative_humidity: Mapped[int] = mapped_column(Integer)
    apparent_temperature: Mapped[float] = mapped_column(Float)

    precipitation: Mapped[float] = mapped_column(Float)
    rain: Mapped[float] = mapped_column(Float)

    weather_code: Mapped[int] = mapped_column(Integer)
    weather_description: Mapped[str] = mapped_column(String(100))

    wind_speed: Mapped[float] = mapped_column(Float)
    wind_direction: Mapped[int] = mapped_column(Integer)


class HourlyWeather(Base):

    __tablename__ = "hourly_weather"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True)

    location: Mapped[str] = mapped_column(String(100))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6))
    longitude: Mapped[float] = mapped_column(Numeric(9, 6))

    forecast_time: Mapped[DateTime] = mapped_column(DateTime)
    fetched_at: Mapped[DateTime] = mapped_column(DateTime)

    temperature: Mapped[float] = mapped_column(Float)
    relative_humidity: Mapped[int] = mapped_column(Integer)
    apparent_temperature: Mapped[float] = mapped_column(Float)

    precipitation: Mapped[float] = mapped_column(Float)
    rain: Mapped[float] = mapped_column(Float)

    weather_code: Mapped[int] = mapped_column(Integer)
    weather_description: Mapped[str] = mapped_column(String(100))

    wind_speed: Mapped[float] = mapped_column(Float)
    wind_direction: Mapped[int] = mapped_column(Integer)
