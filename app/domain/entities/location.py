from dataclasses import dataclass


@dataclass(frozen=True)
class Location:
    name: str
    country: str
    country_code: str
    latitude: float
    longitude: float
    timezone: str
    elevation: float
    admin1: str | None = None
