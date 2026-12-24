import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()

def get_current_weather(city):
    api_key = os.getenv("API_key")
    if not api_key:
        print("API key not found!")
        return None
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?appid={api_key}&q={city}&units=metric"
    try:
        response = requests.get(weather_url, timeout=10)
        response.raise_for_status()

        weather_data = response.json()
        return weather_data

    except requests.exceptions.RequestException as error:
        print("Weather request failed:", error)
        return None

if __name__ == "__main__":
    pprint(get_current_weather("hyderabad"))