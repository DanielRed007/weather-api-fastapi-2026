from functools import lru_cache
from typing import Annotated

from fastapi import Depends

from app.adapters.repositories.open_meteo_service import OpenMeteoWeatherService
from app.application.use_cases.compare_weather import CompareWeatherUseCase
from app.application.use_cases.get_weather import GetWeatherUseCase
from app.config import Settings, get_settings
from app.infrastructure.http_client import HttpClient


@lru_cache
def get_cached_settings() -> Settings:
    return get_settings()


def get_http_client(
    settings: Annotated[Settings, Depends(get_cached_settings)],
) -> HttpClient:
    return HttpClient(
        geocoding_base_url=settings.geocoding_base_url,
        weather_base_url=settings.weather_base_url,
        timeout=settings.http_timeout,
    )


def get_weather_service(
    http_client: Annotated[HttpClient, Depends(get_http_client)],
) -> OpenMeteoWeatherService:
    return OpenMeteoWeatherService(http_client)


def get_weather_use_case(
    service: Annotated[OpenMeteoWeatherService, Depends(get_weather_service)],
) -> GetWeatherUseCase:
    return GetWeatherUseCase(service)


def get_compare_weather_use_case(
    service: Annotated[OpenMeteoWeatherService, Depends(get_weather_service)],
) -> CompareWeatherUseCase:
    return CompareWeatherUseCase(service)
