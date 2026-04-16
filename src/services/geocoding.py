import httpx
from src.core.config import GEOCODING_API_URL
from src.core.exceptions import LocationNotFoundError, APIConnectionError
from src.models.location import Location
from src.services.cache import get_cached_data, set_cached_data

def get_coordinates(city_name: str) -> Location:
    cache_key = f"geocode_{city_name.lower().strip()}"
    cached = get_cached_data(cache_key)
    if cached:
        return Location(**cached)

    try:
        response = httpx.get(GEOCODING_API_URL, params={"name": city_name, "count": 1, "language": "es"})
        response.raise_for_status()
        data = response.json()
        
        if "results" not in data or not data["results"]:
            raise LocationNotFoundError(f"No se encontró la ciudad: {city_name}")
            
        result = data["results"][0]
        location = Location(**result)
        set_cached_data(cache_key, location.model_dump())
        return location
    except httpx.RequestError as e:
        raise APIConnectionError(f"Error de conexión con la API geográfica: {str(e)}")
