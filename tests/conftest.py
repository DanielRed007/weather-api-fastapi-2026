from collections.abc import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient

from app.domain.entities.location import Location
from app.domain.entities.weather import Weather
from app.main import app


@pytest.fixture
async def client() -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac


@pytest.fixture
def sample_location() -> Location:
    return Location(
        name="London",
        country="United Kingdom",
        country_code="GB",
        latitude=51.508,
        longitude=-0.125,
        timezone="Europe/London",
        elevation=25.0,
        admin1="England",
    )


@pytest.fixture
def sample_weather(sample_location: Location) -> Weather:
    return Weather(
        location=sample_location,
        temperature=15.2,
        feels_like=13.8,
        humidity=72,
        precipitation=0.0,
        rain=0.0,
        weather_code=2,
        condition="Partly cloudy",
        cloud_cover=40,
        pressure=1013.5,
        wind_speed=14.4,
        wind_direction=225,
        wind_gusts=22.1,
        is_day=True,
        observed_at="2026-02-18T12:00",
    )
