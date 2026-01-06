import httpx
from app.core.config import WEATHER_API_KEY, WEATHER_BASE_URL, REQUEST_TIMEOUT
from app.core.exceptions import ExternalServiceException


async def fetch_weather_data(city: str):
    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.get(
                WEATHER_BASE_URL,
                params={
                    "q": city,
                    "appid": WEATHER_API_KEY,
                    "units": "metric"
                }
            )
        response.raise_for_status()
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise ExternalServiceException("City not found in weather service")
        raise ExternalServiceException("Weather service returned an error")
    except httpx.RequestError:
        raise ExternalServiceException("Weather service unavailable")

    data = response.json()

    return {
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["main"],
        "wind_speed": data["wind"]["speed"]
    }
