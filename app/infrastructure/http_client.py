from typing import Any

import httpx

from app.domain.exceptions import ExternalApiError


class HttpClient:
    def __init__(
        self,
        geocoding_base_url: str,
        weather_base_url: str,
        timeout: float = 10.0,
    ) -> None:
        self._geocoding_client = httpx.AsyncClient(
            base_url=geocoding_base_url, timeout=timeout
        )
        self._weather_client = httpx.AsyncClient(
            base_url=weather_base_url, timeout=timeout
        )

    async def get_geocoding(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        return await self._get(self._geocoding_client, path, params)

    async def get_weather(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        return await self._get(self._weather_client, path, params)

    async def _get(
        self, client: httpx.AsyncClient, path: str, params: dict[str, Any]
    ) -> dict[str, Any]:
        response = await client.get(path, params=params)
        if response.status_code != 200:
            raise ExternalApiError(str(response.url), response.status_code)
        return response.json()

    async def close(self) -> None:
        await self._geocoding_client.aclose()
        await self._weather_client.aclose()
