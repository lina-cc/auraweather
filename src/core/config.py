import os
from dotenv import load_dotenv
from platformdirs import user_cache_dir

load_dotenv()

GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

CACHE_DIR = user_cache_dir("weather-cli", "your-usuario")
CACHE_EXPIRY_SECONDS = 3600
