# Weather Management API

## Problem Overview
This project implements a REST API using FastAPI and PostgreSQL that stores weather data fetched from an external weather service.  
The API demonstrates state management, external API integration, validation, and testing.

## Use Case
The service allows users to:
- Store weather information for a city
- Retrieve stored weather data
- Add or update personal notes
- Delete stored records

Weather data is fetched from an external API only during creation and stored as a snapshot.

## Assumptions
- Weather data represents a snapshot at the time of creation.
- Notes are user-managed and can be updated without re-fetching weather data.
- No authentication or authorization is required.
- External API availability is not guaranteed and failures are handled gracefully.
- Each request is independent (stateless API).

## Design Decisions
- **Clean Architecture** is used to separate domain logic, application logic, infrastructure, and API layers.
- **Dependency Injection** is applied for database sessions and repositories.
- **PostgreSQL** is used for persistent storage.
- **Pydantic** models are used for strict request and response validation.
- Only one endpoint integrates with the external API to avoid unnecessary external calls.

## API Endpoints
| Method | Endpoint | Description |
|------|---------|------------|
| POST | `/weather` | Fetch and store weather data for a city |
| GET | `/weather/{id}` | Retrieve stored weather data |
| PUT | `/weather/{id}` | Update notes for a weather record |
| DELETE | `/weather/{id}` | Delete a weather record |

## Error Handling
- `404 Not Found` is returned when a record does not exist.
- Validation errors return `422 Unprocessable Entity`.
- External API failures are handled with appropriate error responses.

## How to Run the Project
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
