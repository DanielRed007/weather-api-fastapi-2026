from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    app_debug: bool = True

    geocoding_base_url: str = "https://geocoding-api.open-meteo.com/v1"
    weather_base_url: str = "https://api.open-meteo.com/v1"
    http_timeout: float = 10.0


def get_settings() -> Settings:
    return Settings()
