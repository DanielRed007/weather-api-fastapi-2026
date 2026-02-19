from dataclasses import dataclass

from app.domain.entities.location import Location


@dataclass(frozen=True)
class Weather:
    location: Location
    temperature: float
    feels_like: float
    humidity: int
    precipitation: float
    rain: float
    weather_code: int
    condition: str
    cloud_cover: int
    pressure: float
    wind_speed: float
    wind_direction: int
    wind_gusts: float
    is_day: bool
    observed_at: str
