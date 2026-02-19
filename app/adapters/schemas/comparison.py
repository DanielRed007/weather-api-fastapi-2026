from __future__ import annotations

from pydantic import BaseModel, Field

from app.adapters.schemas.weather import WeatherResponseSchema
from app.domain.entities.weather_comparison import WeatherComparison


class WeatherDiffSchema(BaseModel):
    temperature: float = Field(description="Difference in °C (city1 - city2)")
    feels_like: float
    humidity: int = Field(description="Difference in %")
    precipitation: float
    cloud_cover: int
    pressure: float
    wind_speed: float
    wind_gusts: float


class WeatherComparisonResponseSchema(BaseModel):
    city1: WeatherResponseSchema
    city2: WeatherResponseSchema
    diff: WeatherDiffSchema
    summary: str

    @classmethod
    def from_domain(
        cls, comparison: WeatherComparison
    ) -> WeatherComparisonResponseSchema:
        diff = comparison.diff
        temp_diff = abs(diff.temperature)
        if temp_diff > 0:
            warmer = (
                comparison.city1.location.name
                if diff.temperature > 0
                else comparison.city2.location.name
            )
            colder = (
                comparison.city2.location.name
                if diff.temperature > 0
                else comparison.city1.location.name
            )
            summary = f"{warmer} is {temp_diff}°C warmer than {colder}"
        else:
            summary = "Both cities have the same temperature"

        return cls(
            city1=WeatherResponseSchema.from_domain(comparison.city1),
            city2=WeatherResponseSchema.from_domain(comparison.city2),
            diff=WeatherDiffSchema(
                temperature=diff.temperature,
                feels_like=diff.feels_like,
                humidity=diff.humidity,
                precipitation=diff.precipitation,
                cloud_cover=diff.cloud_cover,
                pressure=diff.pressure,
                wind_speed=diff.wind_speed,
                wind_gusts=diff.wind_gusts,
            ),
            summary=summary,
        )
