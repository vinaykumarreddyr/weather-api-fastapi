from fastapi import APIRouter, Depends
from app.infrastructure.database.session import get_db
from app.infrastructure.database.repository_impl import WeatherRepositoryImpl
from app.application.weather_usecase import WeatherUseCase
from app.schemas.weather_schema import (
    WeatherCreateRequest,
    WeatherUpdateRequest,
    WeatherResponse
)
from app.core.exceptions import ResourceNotFoundException

router = APIRouter()

@router.post("/weather", response_model=WeatherResponse, status_code=201)
async def create_weather(payload: WeatherCreateRequest, db=Depends(get_db)):
    repo = WeatherRepositoryImpl(db)
    usecase = WeatherUseCase(repo)
    return await usecase.create_weather(payload.city)

@router.get("/weather/{weather_id}", response_model=WeatherResponse)
def get_weather(weather_id: int, db=Depends(get_db)):
    repo = WeatherRepositoryImpl(db)
    usecase = WeatherUseCase(repo)
    result = usecase.get_weather(weather_id)
    if not result:
        raise ResourceNotFoundException("Weather record not found")
    return result

@router.put("/weather/{weather_id}", response_model=WeatherResponse)
def update_weather(weather_id: int, payload: WeatherUpdateRequest, db=Depends(get_db)):
    repo = WeatherRepositoryImpl(db)
    usecase = WeatherUseCase(repo)
    updated = usecase.update_notes(weather_id, payload.notes)
    if not updated:
        raise ResourceNotFoundException()
    return updated

@router.delete("/weather/{weather_id}", status_code=204)
def delete_weather(weather_id: int, db=Depends(get_db)):
    repo = WeatherRepositoryImpl(db)
    usecase = WeatherUseCase(repo)
    deleted = usecase.delete_weather(weather_id)
    if not deleted:
        raise ResourceNotFoundException()
