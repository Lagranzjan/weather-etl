import requests


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }
    response = requests.get(url, params=params)

    if response.status_code != 200:
        raise Exception(f"Geocoding API error: {response.status_code}")

    data = response.json()

    if not data.get("results"):
        raise ValueError(f"Nie znaleziono miasta: {city}")

    result = data["results"][0]
    return {
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "country": result["country"]
    }


def get_weather(latitude, longitude, date):
    url = "https://historical-forecast-api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": date,
        "end_date": date,
        "hourly": "temperature_2m",
        "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean,precipitation_sum,sunrise,sunset",
        "timezone": "auto"
    }
    response = requests.get(url, params=params)

    if response.status_code != 200:
        raise Exception(f"Weather API error: {response.status_code}")

    return response.json()