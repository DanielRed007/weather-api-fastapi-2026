import asyncio

from app.application.interfaces.weather_service import WeatherServiceInterface
from app.domain.entities.weather_comparison import WeatherComparison, WeatherDiff


class CompareWeatherUseCase:
    def __init__(self, weather_service: WeatherServiceInterface) -> None:
        self._weather_service = weather_service

    async def execute(self, city1: str, city2: str) -> WeatherComparison:
        city1, city2 = city1.strip(), city2.strip()
        if not city1 or not city2:
            raise ValueError("Both city names must not be empty.")

        w1, w2 = await asyncio.gather(
            self._weather_service.get_weather_by_city(city1),
            self._weather_service.get_weather_by_city(city2),
        )

        diff = WeatherDiff(
            temperature=round(w1.temperature - w2.temperature, 1),
            feels_like=round(w1.feels_like - w2.feels_like, 1),
            humidity=w1.humidity - w2.humidity,
            precipitation=round(w1.precipitation - w2.precipitation, 2),
            cloud_cover=w1.cloud_cover - w2.cloud_cover,
            pressure=round(w1.pressure - w2.pressure, 2),
            wind_speed=round(w1.wind_speed - w2.wind_speed, 1),
            wind_gusts=round(w1.wind_gusts - w2.wind_gusts, 1),
        )

        return WeatherComparison(city1=w1, city2=w2, diff=diff)
