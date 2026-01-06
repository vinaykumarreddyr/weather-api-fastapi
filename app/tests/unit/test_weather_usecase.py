import pytest
from datetime import datetime
from app.application.weather_usecase import WeatherUseCase
from app.domain.entities import Weather

class FakeWeatherRepository:
    def __init__(self):
        self.storage = {}
        self.counter = 1

    def save(self, weather: Weather):
        weather_dict = weather.__dict__.copy()
        weather_dict["id"] = self.counter
        self.storage[self.counter] = weather_dict
        self.counter += 1
        return weather_dict

    def get_by_id(self, weather_id: int):
        return self.storage.get(weather_id)

    def update_notes(self, weather_id: int, notes: str):
        record = self.storage.get(weather_id)
        if not record:
            return None
        record["notes"] = notes
        return record

    def delete(self, weather_id: int):
        return self.storage.pop(weather_id, None)
@pytest.fixture
def mock_weather_data(monkeypatch):
    async def fake_fetch_weather(city: str):
        return {
            "temperature": 30.5,
            "humidity": 70,
            "condition": "Clear",
            "wind_speed": 3.5
        }

    monkeypatch.setattr(
        "app.application.weather_usecase.fetch_weather_data",
        fake_fetch_weather
    )
@pytest.mark.asyncio
async def test_create_weather_success(mock_weather_data):
    repo = FakeWeatherRepository()
    usecase = WeatherUseCase(repo)

    result = await usecase.create_weather("Chennai")

    assert result["city"] == "Chennai"
    assert result["temperature"] == 30.5
    assert result["humidity"] == 70
    assert result["condition"] == "Clear"
    assert "id" in result
def test_update_weather_notes():
    repo = FakeWeatherRepository()
    usecase = WeatherUseCase(repo)

    weather = Weather(
        city="Chennai",
        temperature=30,
        humidity=60,
        condition="Clear",
        wind_speed=3,
        created_at=datetime.utcnow()
    )

    saved = repo.save(weather)
    updated = usecase.update_notes(saved["id"], "Hot day")

    assert updated["notes"] == "Hot day"
def test_get_weather_by_id():
    repo = FakeWeatherRepository()
    usecase = WeatherUseCase(repo)

    weather = Weather(
        city="Delhi",
        temperature=28,
        humidity=55,
        condition="Cloudy",
        wind_speed=2,
        created_at=datetime.utcnow()
    )

    saved = repo.save(weather)
    result = usecase.get_weather(saved["id"])

    assert result["city"] == "Delhi"
def test_delete_weather():
    repo = FakeWeatherRepository()
    usecase = WeatherUseCase(repo)

    weather = Weather(
        city="Mumbai",
        temperature=32,
        humidity=80,
        condition="Humid",
        wind_speed=4,
        created_at=datetime.utcnow()
    )

    saved = repo.save(weather)
    deleted = usecase.delete_weather(saved["id"])

    assert deleted is not None
    assert repo.get_by_id(saved["id"]) is None
