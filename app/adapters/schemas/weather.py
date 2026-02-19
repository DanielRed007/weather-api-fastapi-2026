from __future__ import annotations

from pydantic import BaseModel, Field

from app.domain.entities.weather import Weather


class LocationSchema(BaseModel):
    name: str
    country: str
    country_code: str
    latitude: float
    longitude: float
    timezone: str
    elevation: float
    admin1: str | None = None


class WeatherResponseSchema(BaseModel):
    location: LocationSchema
    temperature: float = Field(description="Air temperature at 2m in °C")
    feels_like: float = Field(description="Apparent temperature in °C")
    humidity: int = Field(description="Relative humidity in %")
    precipitation: float = Field(description="Precipitation in mm")
    rain: float = Field(description="Rain in mm")
    condition: str = Field(description="Human-readable weather description")
    weather_code: int = Field(description="WMO weather code")
    cloud_cover: int = Field(description="Cloud cover in %")
    pressure: float = Field(description="Mean sea-level pressure in hPa")
    wind_speed: float = Field(description="Wind speed at 10m in km/h")
    wind_direction: int = Field(description="Wind direction in degrees")
    wind_gusts: float = Field(description="Wind gusts at 10m in km/h")
    is_day: bool
    observed_at: str = Field(description="Observation time (ISO 8601)")

    @classmethod
    def from_domain(cls, weather: Weather) -> WeatherResponseSchema:
        loc = weather.location
        return cls(
            location=LocationSchema(
                name=loc.name,
                country=loc.country,
                country_code=loc.country_code,
                latitude=loc.latitude,
                longitude=loc.longitude,
                timezone=loc.timezone,
                elevation=loc.elevation,
                admin1=loc.admin1,
            ),
            temperature=weather.temperature,
            feels_like=weather.feels_like,
            humidity=weather.humidity,
            precipitation=weather.precipitation,
            rain=weather.rain,
            condition=weather.condition,
            weather_code=weather.weather_code,
            cloud_cover=weather.cloud_cover,
            pressure=weather.pressure,
            wind_speed=weather.wind_speed,
            wind_direction=weather.wind_direction,
            wind_gusts=weather.wind_gusts,
            is_day=weather.is_day,
            observed_at=weather.observed_at,
        )
