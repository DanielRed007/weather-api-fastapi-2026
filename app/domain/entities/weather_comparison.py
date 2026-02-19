from dataclasses import dataclass

from app.domain.entities.weather import Weather


@dataclass(frozen=True)
class WeatherDiff:
    temperature: float
    feels_like: float
    humidity: int
    precipitation: float
    cloud_cover: int
    pressure: float
    wind_speed: float
    wind_gusts: float


@dataclass(frozen=True)
class WeatherComparison:
    city1: Weather
    city2: Weather
    diff: WeatherDiff
