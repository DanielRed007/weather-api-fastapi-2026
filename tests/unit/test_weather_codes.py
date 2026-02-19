from app.application.use_cases.weather_codes import describe_weather_code


def test_known_code_returns_description():
    assert describe_weather_code(0) == "Clear sky"
    assert describe_weather_code(95) == "Thunderstorm"


def test_unknown_code_returns_fallback():
    result = describe_weather_code(999)
    assert "Unknown" in result
    assert "999" in result
