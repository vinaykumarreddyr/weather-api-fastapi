from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Weather:
    city: str
    temperature: float
    humidity: int
    condition: str
    wind_speed: float
    created_at: datetime
    notes: Optional[str] = None
