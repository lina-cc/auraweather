import pytest
from unittest.mock import patch, mock_open
import time
from src.services.cache import get_cached_data, set_cached_data

def test_cache_set_and_get():
    # Arrange
    key = "test_key"
    data = {"temperature": 25.0}
    
    # Act
    set_cached_data(key, data)
    retrieved = get_cached_data(key)
    
    # Assert
    assert retrieved == data

@patch("src.services.cache.time.time")
def test_cache_expiry(mock_time):
    key = "test_expiry_key"
    data = {"temperature": 10.0}
    
    # Mock current time at 0
    mock_time.return_value = 0
    set_cached_data(key, data)
    
    # Access it at time 1000 (valid, since expiry is 3600)
    mock_time.return_value = 1000
    assert get_cached_data(key) == data
    
    # Access it at time 4000 (expired)
    mock_time.return_value = 4000
    assert get_cached_data(key) is None
