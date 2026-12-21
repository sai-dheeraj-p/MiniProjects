import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()

def get_current_weather():
    city = input("Please enter a city name:")
    weather_url=f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_key")}&q={city}&units=metric"

    weather_data = requests.get(weather_url).json()
    #pprint(weather_data)
    print(f"current weather:{weather_data['name']}")
    print(f"current temp:{weather_data['main']['temp']}")
    print(f"humidity:{weather_data['main']['humidity']}")
    print(f"wind speed:{weather_data['wind']['speed']}")
    print(f"weather description:{weather_data['weather'][0]['description']}")

if __name__=="__main__":
    get_current_weather()