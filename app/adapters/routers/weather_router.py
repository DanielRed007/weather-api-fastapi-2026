from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.adapters.schemas.comparison import WeatherComparisonResponseSchema
from app.adapters.schemas.errors import ErrorResponseSchema
from app.adapters.schemas.weather import WeatherResponseSchema
from app.application.use_cases.compare_weather import CompareWeatherUseCase
from app.application.use_cases.get_weather import GetWeatherUseCase
from app.domain.exceptions import CityNotFoundError, WeatherDomainError
from app.infrastructure.dependencies import (
    get_compare_weather_use_case,
    get_weather_use_case,
)

router = APIRouter(prefix="/api/v1/weather", tags=["weather"])


@router.get(
    "",
    response_model=WeatherResponseSchema,
    responses={
        404: {"model": ErrorResponseSchema},
        502: {"model": ErrorResponseSchema},
    },
    summary="Get current weather by city name",
)
async def get_weather(
    city: Annotated[str, Query(min_length=1, description="City name, e.g. 'London'")],
    use_case: Annotated[GetWeatherUseCase, Depends(get_weather_use_case)],
) -> WeatherResponseSchema:
    try:
        weather = await use_case.execute(city)
        return WeatherResponseSchema.from_domain(weather)
    except CityNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
    except WeatherDomainError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc)
        ) from exc


@router.get(
    "/compare",
    response_model=WeatherComparisonResponseSchema,
    responses={
        404: {"model": ErrorResponseSchema},
        502: {"model": ErrorResponseSchema},
    },
    summary="Compare weather between two cities",
)
async def compare_weather(
    city1: Annotated[str, Query(min_length=1, description="First city, e.g. 'London'")],
    city2: Annotated[str, Query(min_length=1, description="Second city, e.g. 'Paris'")],
    use_case: Annotated[CompareWeatherUseCase, Depends(get_compare_weather_use_case)],
) -> WeatherComparisonResponseSchema:
    try:
        comparison = await use_case.execute(city1, city2)
        return WeatherComparisonResponseSchema.from_domain(comparison)
    except CityNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
    except WeatherDomainError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc)
        ) from exc
