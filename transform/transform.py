def transform_daily(city, date, coords, weather_data):
    daily = weather_data["daily"]
    return {
        "miasto": city,
        "kraj": coords["country"],
        "data": date,
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "temp_max": daily["temperature_2m_max"][0],
        "temp_min": daily["temperature_2m_min"][0],
        "temp_mean": daily["temperature_2m_mean"][0],
        "precipitation_sum": daily["precipitation_sum"][0],
        "sunrise": daily["sunrise"][0],
        "sunset": daily["sunset"][0]
    }

def transform_hourly(city, date, coords, weather_data):
    hourly = weather_data["hourly"]
    rows = []
    for i, hour in enumerate(hourly["time"]):
        rows.append({
            "miasto": city,
            "data": date,
            "latitude": coords["latitude"],
            "longitude": coords["longitude"],
            "datetime": hour,
            "temperature": hourly["temperature_2m"][i]
        })
    return rows