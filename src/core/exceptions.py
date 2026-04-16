class WeatherAppError(Exception):
    """Excepción base para la aplicación"""
    pass

class LocationNotFoundError(WeatherAppError):
    """Lanzada cuando no se encuentra la ciudad"""
    pass

class APIConnectionError(WeatherAppError):
    """Lanzada cuando la API falla"""
    pass
