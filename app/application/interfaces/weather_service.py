from typing import Protocol

from app.domain.entities.weather import Weather


class WeatherServiceInterface(Protocol):
    async def get_weather_by_city(self, city: str) -> Weather: ...
