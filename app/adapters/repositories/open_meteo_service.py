from typing import Any

from app.application.use_cases.weather_codes import describe_weather_code
from app.domain.entities.location import Location
from app.domain.entities.weather import Weather
from app.domain.exceptions import CityNotFoundError, WeatherFetchError
from app.infrastructure.http_client import HttpClient


class OpenMeteoWeatherService:
    GEOCODING_URL = "/search"
    WEATHER_URL = "/forecast"
    WEATHER_PARAMS = (
        "temperature_2m,relative_humidity_2m,apparent_temperature,"
        "precipitation,rain,weather_code,cloud_cover,pressure_msl,"
        "wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day"
    )

    def __init__(self, http_client: HttpClient) -> None:
        self._client = http_client

    async def get_weather_by_city(self, city: str) -> Weather:
        location = await self._geocode(city)
        return await self._fetch_weather(location)

    async def _geocode(self, city: str) -> Location:
        response = await self._client.get_geocoding(
            self.GEOCODING_URL,
            params={"name": city, "count": 1},
        )
        results: list[dict[str, Any]] = response.get("results", [])
        if not results:
            raise CityNotFoundError(city)

        r = results[0]
        return Location(
            name=r["name"],
            country=r.get("country", ""),
            country_code=r.get("country_code", ""),
            latitude=r["latitude"],
            longitude=r["longitude"],
            timezone=r.get("timezone", "UTC"),
            elevation=r.get("elevation", 0.0),
            admin1=r.get("admin1"),
        )

    async def _fetch_weather(self, location: Location) -> Weather:
        response = await self._client.get_weather(
            self.WEATHER_URL,
            params={
                "latitude": location.latitude,
                "longitude": location.longitude,
                "current": self.WEATHER_PARAMS,
            },
        )
        current: dict[str, Any] | None = response.get("current")
        if not current:
            raise WeatherFetchError(location.name, "Missing 'current' key in response")

        return Weather(
            location=location,
            temperature=current["temperature_2m"],
            feels_like=current["apparent_temperature"],
            humidity=current["relative_humidity_2m"],
            precipitation=current["precipitation"],
            rain=current["rain"],
            weather_code=current["weather_code"],
            condition=describe_weather_code(current["weather_code"]),
            cloud_cover=current["cloud_cover"],
            pressure=current["pressure_msl"],
            wind_speed=current["wind_speed_10m"],
            wind_direction=current["wind_direction_10m"],
            wind_gusts=current["wind_gusts_10m"],
            is_day=bool(current["is_day"]),
            observed_at=current["time"],
        )
