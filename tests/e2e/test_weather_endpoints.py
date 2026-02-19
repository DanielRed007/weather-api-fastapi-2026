from httpx import AsyncClient


async def test_get_weather_valid_city_returns_200(client: AsyncClient):
    response = await client.get("/api/v1/weather", params={"city": "London"})
    assert response.status_code == 200
    data = response.json()
    assert data["location"]["name"] == "London"
    assert "temperature" in data
    assert "condition" in data


async def test_get_weather_unknown_city_returns_404(client: AsyncClient):
    response = await client.get(
        "/api/v1/weather", params={"city": "Zzzznonexistent9999"}
    )
    assert response.status_code == 404
    assert "detail" in response.json()


async def test_get_weather_missing_param_returns_422(client: AsyncClient):
    response = await client.get("/api/v1/weather")
    assert response.status_code == 422


async def test_compare_returns_both_cities(client: AsyncClient):
    response = await client.get(
        "/api/v1/weather/compare", params={"city1": "London", "city2": "Paris"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "city1" in data
    assert "city2" in data
    assert "diff" in data
    assert "summary" in data


async def test_compare_missing_param_returns_422(client: AsyncClient):
    response = await client.get(
        "/api/v1/weather/compare", params={"city1": "London"}
    )
    assert response.status_code == 422
