class WeatherDomainError(Exception):
    pass


class CityNotFoundError(WeatherDomainError):
    def __init__(self, city: str) -> None:
        super().__init__(f"City not found: '{city}'")
        self.city = city


class WeatherFetchError(WeatherDomainError):
    def __init__(self, city: str, reason: str) -> None:
        super().__init__(f"Could not fetch weather for '{city}': {reason}")
        self.city = city
        self.reason = reason


class ExternalApiError(WeatherDomainError):
    def __init__(self, url: str, status_code: int) -> None:
        super().__init__(f"External API error at {url}: HTTP {status_code}")
        self.url = url
        self.status_code = status_code
