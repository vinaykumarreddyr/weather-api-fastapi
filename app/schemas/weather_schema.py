from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WeatherCreateRequest(BaseModel):
    city: str

class WeatherUpdateRequest(BaseModel):
    notes: str

class WeatherResponse(BaseModel):
    id: int
    city: str
    temperature: float
    humidity: int
    condition: str
    wind_speed: float
    notes: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
