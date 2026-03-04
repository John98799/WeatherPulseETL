

import requests
from datetime import datetime
import json 
import os

base_url = "https://api.open-meteo.com/v1/forecast"



def fetch_weather(latitude=5.6037, longitude=-0.1870):
    """
    Fetch hourly temperature data for Kumasi.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m",
        "timezone": "UTC"}
    
    response = requests.get(base_url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def save_raw_data(data):
    os.makedirs("raw_data", exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"raw_data/weather_raw_{timestamp}.json"
    
    with open(filename, "w") as f:
        json.dump(data, f)
        
    return filename










"""
if __name__ == "__main__":
    print("Fetching weather data...")
    raw_data = fetch_weather()
    file_path = save_raw_data(raw_data)
    print(f"Raw data saved to {file_path}")"""



  
