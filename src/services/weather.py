import httpx
from src.core.config import WEATHER_API_URL
from src.core.exceptions import APIConnectionError
from src.models.weatherData import WeatherData, ForecastData, DailyForecast
from src.services.cache import get_cached_data, set_cached_data

def get_current_weather(lat: float, lon: float) -> WeatherData:
    cache_key = f"weather_current_{lat}_{lon}"
    cached = get_cached_data(cache_key)
    if cached:
        return WeatherData(**cached)

    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code"
    }
    try:
        response = httpx.get(WEATHER_API_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        if "current" not in data:
            raise APIConnectionError("La respuesta de la API no contiene datos del clima actual.")
            
        current = data["current"]
        weather_data = WeatherData(
            temperature=current.get("temperature_2m", 0.0),
            humidity=current.get("relative_humidity_2m", 0.0),
            precipitation=current.get("precipitation", 0.0),
            windspeed=current.get("wind_speed_10m", 0.0),
            weathercode=current.get("weather_code", 0)
        )
        set_cached_data(cache_key, weather_data.model_dump())
        return weather_data
    except httpx.RequestError as e:
        raise APIConnectionError(f"Error de conexión con la API de clima: {str(e)}")

def get_forecast(lat: float, lon: float) -> ForecastData:
    cache_key = f"weather_forecast_{lat}_{lon}"
    cached = get_cached_data(cache_key)
    if cached:
        return ForecastData(**cached)

    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "auto"
    }
    
    try:
        response = httpx.get(WEATHER_API_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        if "daily" not in data:
            raise APIConnectionError("La respuesta de la API no contiene pronóstico.")
            
        daily = data["daily"]
        forecast_list = []
        
        # Open-Meteo returns parallel arrays
        dates = daily.get("time", [])
        for i in range(len(dates)):
            if i >= 5: # Limit to 5 days
                break
            forecast_list.append(DailyForecast(
                date=dates[i],
                max_temp=daily.get("temperature_2m_max", [])[i],
                min_temp=daily.get("temperature_2m_min", [])[i],
                weathercode=daily.get("weather_code", [])[i],
                precip_prob=daily.get("precipitation_probability_max", [])[i]
            ))
            
        forecast_data = ForecastData(daily=forecast_list)
        set_cached_data(cache_key, forecast_data.model_dump())
        return forecast_data
        
    except httpx.RequestError as e:
        raise APIConnectionError(f"Error de conexión con la API de clima: {str(e)}")
