from fastapi import FastAPI
from app.api.weather_controller import router
from app.infrastructure.database.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Weather Clean Architecture API")

app.include_router(router)
