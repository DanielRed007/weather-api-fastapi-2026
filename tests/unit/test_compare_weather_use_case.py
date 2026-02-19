from dataclasses import replace
from unittest.mock import AsyncMock

import pytest

from app.application.use_cases.compare_weather import CompareWeatherUseCase
from app.domain.entities.weather import Weather


async def test_diff_is_computed_correctly(sample_weather: Weather):
    london = sample_weather
    paris = replace(
        sample_weather,
        temperature=12.0,
        location=replace(sample_weather.location, name="Paris"),
    )

    mock_service = AsyncMock()
    mock_service.get_weather_by_city.side_effect = [london, paris]

    use_case = CompareWeatherUseCase(mock_service)
    result = await use_case.execute("London", "Paris")

    assert result.diff.temperature == pytest.approx(3.2, abs=0.01)
    assert result.city1.location.name == "London"
    assert result.city2.location.name == "Paris"


async def test_raises_on_empty_city(sample_weather: Weather):
    mock_service = AsyncMock()
    use_case = CompareWeatherUseCase(mock_service)

    with pytest.raises(ValueError, match="Both city names must not be empty"):
        await use_case.execute("London", "  ")
