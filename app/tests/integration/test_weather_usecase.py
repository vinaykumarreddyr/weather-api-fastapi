import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.infrastructure.database.session import get_db, Base
# =========================
# POSTGRES TEST DATABASE
# =========================

SQLALCHEMY_DATABASE_URL = (
    "postgresql+psycopg2://postgres:password@localhost:5432/weather_test_db"
)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=False
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db


# =========================
# CLIENT FIXTURE  ✅ REQUIRED
# =========================

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)

    with TestClient(app) as c:
        yield c

    Base.metadata.drop_all(bind=engine)

# =========================
# TESTS
# =========================

def test_create_weather(client):
    response = client.post("/weather", json={"city": "Chennai"})
    assert response.status_code == 201

def test_get_weather_by_id(client):
    # Create record first
    create_resp = client.post("/weather", json={"city": "Delhi"})
    assert create_resp.status_code == 201

    weather_id = create_resp.json()["id"]

    # Fetch record
    get_resp = client.get(f"/weather/{weather_id}")
    assert get_resp.status_code == 200

    data = get_resp.json()
    assert data["city"] == "Delhi"
    assert "temperature" in data

def test_update_weather_notes(client):
    # Create record
    create_resp = client.post("/weather", json={"city": "Mumbai"})
    assert create_resp.status_code == 201

    weather_id = create_resp.json()["id"]

    # Update notes
    update_resp = client.put(
        f"/weather/{weather_id}",
        json={"notes": "Very humid day"}
    )

    assert update_resp.status_code == 200
    assert update_resp.json()["notes"] == "Very humid day"


def test_delete_weather(client):
    # Create record
    create_resp = client.post("/weather", json={"city": "Bangalore"})
    assert create_resp.status_code == 201

    weather_id = create_resp.json()["id"]

    # Delete record
    delete_resp = client.delete(f"/weather/{weather_id}")
    assert delete_resp.status_code == 204

    # Verify deletion
    get_resp = client.get(f"/weather/{weather_id}")
    assert get_resp.status_code == 404

def test_get_weather_not_found(client):
    response = client.get("/weather/99999")
    assert response.status_code == 404

