

import requests
from datetime import datetime
import json 
import os

base_url = "https://api.open-meteo.com/v1/forecast"



def fetch_weather(latitude=6.6666, longitude=1.6163):
    """
    Fetch hourly temperature data for Kumasi.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m",
        "timezone": "UTC"}
    
    res = requests.get(base_url, params=params, timeout=10)
    res.raise_for_status()
    return res.json()

def save_raw_data(data):
    os.makedirs("raw_data", exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d")
    filename = f"raw_data/weather_raw_{timestamp}.json"
    
    with open(filename, "w") as f:
        json.dump(data, f)
        
    return filename


