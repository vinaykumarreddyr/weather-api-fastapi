from app.domain.repositories import WeatherRepository
from app.infrastructure.database.models import WeatherModel

class WeatherRepositoryImpl(WeatherRepository):

    def __init__(self, db):
        self.db = db

    def save(self, weather):
        record = WeatherModel(**weather.__dict__)
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        return record

    def get_by_id(self, weather_id: int):
        return self.db.query(WeatherModel).filter(
            WeatherModel.id == weather_id
        ).first()

    def update_notes(self, weather_id: int, notes: str):
        record = self.get_by_id(weather_id)
        if not record:
            return None
        record.notes = notes
        self.db.commit()
        self.db.refresh(record)
        return record

    def delete(self, weather_id: int):
        record = self.get_by_id(weather_id)
        if not record:
            return None
        self.db.delete(record)
        self.db.commit()
        return record
