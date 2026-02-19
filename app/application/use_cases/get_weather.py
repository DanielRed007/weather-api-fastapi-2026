from app.application.interfaces.weather_service import WeatherServiceInterface
from app.domain.entities.weather import Weather


class GetWeatherUseCase:
    def __init__(self, weather_service: WeatherServiceInterface) -> None:
        self._weather_service = weather_service

    async def execute(self, city: str) -> Weather:
        city = city.strip()
        if not city:
            raise ValueError("City name must not be empty.")
        return await self._weather_service.get_weather_by_city(city)
