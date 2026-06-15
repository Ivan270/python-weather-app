import os
from pprint import pprint

import requests
from dotenv import load_dotenv

load_dotenv()


def get_current_weather(city="Santiago"):
    request_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv('API_KEY')}&units=metric&lang=es"
    data = requests.get(request_url).json()

    return data


if __name__ == "__main__":
    print("\n*** Get Current Weather Condicions ***\n")
    city = input("Please Enter a city name: ")

    # Validation: empty strings or only spaces
    if not bool(city.strip()):
        city = "Santiago"  # default value

    weather_data = get_current_weather(city)

    print("\n")
    pprint(weather_data)
