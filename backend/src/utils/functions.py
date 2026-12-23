import os
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

import requests
from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
IP_API_KEY = os.getenv("IP_API_KEY")

def get_geolocation(client_ip):
    base = f"https://api.ipgeolocation.io/v2/ipgeo?apiKey={IP_API_KEY}"
    url = f"{base}&ip={client_ip}" if client_ip else base
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    return r.json()


def get_open_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric&lang=tr"
    response = requests.get(url)
    weather_data = response.json()
    formatted_weather = f"Weather: {weather_data['weather'][0]['description']}, Temperature: {weather_data['main']['temp']}°C, wind speed: {weather_data['wind']['speed']} m/s"
    return formatted_weather

def get_daily_forecast(city):
    """Return up to 6 daily summaries for a city, or None if it is unknown.

    OpenWeather gives 5 days of 3-hour slots; they are grouped by the
    destination's local date.
    """
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/forecast",
        params={"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric", "lang": "tr"},
        timeout=5,
    )
    if response.status_code == 404:
        return None
    response.raise_for_status()
    data = response.json()

    local_tz = timezone(timedelta(seconds=data["city"]["timezone"]))
    slots_by_day = defaultdict(list)
    for slot in data["list"]:
        slots_by_day[datetime.fromtimestamp(slot["dt"], local_tz).date()].append(slot)

    return [
        {
            "date": day,
            "min": round(min(s["main"]["temp_min"] for s in slots)),
            "max": round(max(s["main"]["temp_max"] for s in slots)),
            "rain_chance": round(max(s.get("pop", 0) for s in slots) * 100),
            "wind": max(s["wind"]["speed"] for s in slots),
            "description": Counter(s["weather"][0]["description"] for s in slots).most_common(1)[0][0],
        }
        for day, slots in sorted(slots_by_day.items())
    ]


def get_motivational_quote():
    url = "https://zenquotes.io/api/random"

    response = requests.get(url)
    data = response.json()

    quote = data[0]["q"]
    author = data[0]["a"]

    return f'"{quote}" — {author}'
