import httpx
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = os.getenv("BASE_URL")

def get_weather(city: str):
    url = f"{BASE_URL}/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = httpx.get(url, params=params, timeout=10)
    return response

if __name__ == "__main__":
    res = get_weather("Chennai")
    print("Status Code:", res.status_code)
    print("Response:", res.json())
