from pydantic import BaseModel

class Location(BaseModel):
    id: int
    name: str
    latitude: float
    longitude: float
    country: str | None = None
