import pytest
from src.services.weather import get_current_weather, get_forecast

def test_get_current_weather():
    # Buenos Aires coordinates
    weather = get_current_weather(-34.61315, -58.37723)
    assert isinstance(weather.temperature, float)
    assert isinstance(weather.windspeed, float)
    assert isinstance(weather.humidity, float)
    assert isinstance(weather.precipitation, float)
    assert isinstance(weather.weathercode, int)
    assert weather.condition != ""

def test_get_forecast():
    forecast = get_forecast(-34.61315, -58.37723)
    assert len(forecast.daily) > 0
    assert len(forecast.daily) <= 5
    assert isinstance(forecast.daily[0].date, str)
    assert isinstance(forecast.daily[0].max_temp, float)

