from unittest.mock import AsyncMock

import pytest

from app.application.use_cases.get_weather import GetWeatherUseCase
from app.domain.entities.weather import Weather


async def test_execute_returns_weather(sample_weather: Weather):
    mock_service = AsyncMock()
    mock_service.get_weather_by_city.return_value = sample_weather

    use_case = GetWeatherUseCase(mock_service)
    result = await use_case.execute("London")

    assert result.location.name == "London"
    mock_service.get_weather_by_city.assert_called_once_with("London")


async def test_execute_strips_whitespace(sample_weather: Weather):
    mock_service = AsyncMock()
    mock_service.get_weather_by_city.return_value = sample_weather

    use_case = GetWeatherUseCase(mock_service)
    await use_case.execute("  London  ")

    mock_service.get_weather_by_city.assert_called_once_with("London")


async def test_execute_raises_on_empty_city():
    mock_service = AsyncMock()
    use_case = GetWeatherUseCase(mock_service)

    with pytest.raises(ValueError, match="City name must not be empty"):
        await use_case.execute("   ")
