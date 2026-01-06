from abc import ABC, abstractmethod
from app.domain.entities import Weather

class WeatherRepository(ABC):

    @abstractmethod
    def save(self, weather: Weather):
        pass

    @abstractmethod
    def get_by_id(self, weather_id: int):
        pass

    @abstractmethod
    def update_notes(self, weather_id: int, notes: str):
        pass

    @abstractmethod
    def delete(self, weather_id: int):
        pass
