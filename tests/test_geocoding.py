import pytest
from src.services.geocoding import get_coordinates
from src.core.exceptions import LocationNotFoundError

def test_get_coordinates_valid_city():
    location = get_coordinates("Buenos Aires")
    assert location.name == "Buenos Aires"
    assert location.country == "Argentina"
    assert isinstance(location.latitude, float)
    assert isinstance(location.longitude, float)

def test_get_coordinates_invalid_city():
    with pytest.raises(LocationNotFoundError):
        get_coordinates("CiudadQueNoExiste123")
