from datetime import datetime
from app.domain.entities import Weather
from app.domain.repositories import WeatherRepository
from app.infrastructure.external.openweather_client import fetch_weather_data

class WeatherUseCase:

    def __init__(self, repository: WeatherRepository):
        self.repository = repository

    async def create_weather(self, city: str):
        data = await fetch_weather_data(city)

        weather = Weather(
            city=city,
            temperature=data["temperature"],
            humidity=data["humidity"],
            condition=data["condition"],
            wind_speed=data["wind_speed"],
            created_at=datetime.utcnow()
        )
        return self.repository.save(weather)

    def get_weather(self, weather_id: int):
        return self.repository.get_by_id(weather_id)

    def update_notes(self, weather_id: int, notes: str):
        return self.repository.update_notes(weather_id, notes)

    def delete_weather(self, weather_id: int):
        return self.repository.delete(weather_id)
