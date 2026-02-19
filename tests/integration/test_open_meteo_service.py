from unittest.mock import AsyncMock

import pytest

from app.adapters.repositories.open_meteo_service import OpenMeteoWeatherService
from app.domain.exceptions import CityNotFoundError, WeatherFetchError


async def test_geocode_city_not_found():
    mock_client = AsyncMock()
    mock_client.get_geocoding.return_value = {"results": []}

    service = OpenMeteoWeatherService(mock_client)

    with pytest.raises(CityNotFoundError):
        await service.get_weather_by_city("ThisCityDoesNotExist999")


async def test_missing_current_key_raises_weather_fetch_error():
    mock_client = AsyncMock()
    mock_client.get_geocoding.return_value = {
        "results": [
            {
                "name": "London",
                "country": "United Kingdom",
                "country_code": "GB",
                "latitude": 51.508,
                "longitude": -0.125,
                "timezone": "Europe/London",
                "elevation": 25.0,
                "admin1": "England",
            }
        ]
    }
    mock_client.get_weather.return_value = {}

    service = OpenMeteoWeatherService(mock_client)

    with pytest.raises(WeatherFetchError, match="Missing 'current' key"):
        await service.get_weather_by_city("London")


async def test_successful_weather_fetch():
    mock_client = AsyncMock()
    mock_client.get_geocoding.return_value = {
        "results": [
            {
                "name": "London",
                "country": "United Kingdom",
                "country_code": "GB",
                "latitude": 51.508,
                "longitude": -0.125,
                "timezone": "Europe/London",
                "elevation": 25.0,
                "admin1": "England",
            }
        ]
    }
    mock_client.get_weather.return_value = {
        "current": {
            "temperature_2m": 15.2,
            "apparent_temperature": 13.8,
            "relative_humidity_2m": 72,
            "precipitation": 0.0,
            "rain": 0.0,
            "weather_code": 2,
            "cloud_cover": 40,
            "pressure_msl": 1013.5,
            "wind_speed_10m": 14.4,
            "wind_direction_10m": 225,
            "wind_gusts_10m": 22.1,
            "is_day": 1,
            "time": "2026-02-18T12:00",
        }
    }

    service = OpenMeteoWeatherService(mock_client)
    result = await service.get_weather_by_city("London")

    assert result.location.name == "London"
    assert result.temperature == 15.2
    assert result.condition == "Partly cloudy"
    assert result.is_day is True
