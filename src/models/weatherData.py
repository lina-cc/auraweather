from pydantic import BaseModel
from typing import List

class WeatherData(BaseModel):
    temperature: float
    humidity: float = 0.0
    precipitation: float = 0.0
    windspeed: float
    weathercode: int

    @property
    def condition(self) -> str:
        if self.weathercode == 0:
            return "Cielo despejado"
        elif self.weathercode in [1, 2, 3]:
            return "Parcialmente nublado"
        elif 50 <= self.weathercode < 70:
            return "Lluvia"
        elif 70 <= self.weathercode < 80:
            return "Nieve"
        else:
            return "Condiciones mixtas"

class DailyForecast(BaseModel):
    date: str
    max_temp: float
    min_temp: float
    weathercode: int
    precip_prob: float = 0.0
    
    @property
    def condition(self) -> str:
        if self.weathercode == 0:
            return "Cielo despejado"
        elif self.weathercode in [1, 2, 3]:
            return "Parcialmente nublado"
        elif 50 <= self.weathercode < 70:
            return "Lluvia"
        elif 70 <= self.weathercode < 80:
            return "Nieve"
        else:
            return "Condiciones mixtas"

class ForecastData(BaseModel):
    daily: List[DailyForecast]
