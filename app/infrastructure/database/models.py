from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from app.infrastructure.database.session import Base

class WeatherModel(Base):
    __tablename__ = "weather_records"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String, nullable=False)
    temperature = Column(Float, nullable=False)
    humidity = Column(Integer, nullable=False)
    condition = Column(String)
    wind_speed = Column(Float)
    notes = Column(Text)
    created_at = Column(DateTime)
