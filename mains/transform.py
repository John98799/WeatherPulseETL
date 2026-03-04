
import pandas as pd
import os

def transform_weather_data(raw_json):
     times = raw_json["hourly"]["time"]
     temps = raw_json["hourly"]["temperature_2m"]
     
     df = pd.DataFrame({
         "timestamp": times,
         "temperature": temps 
     })
     
     df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
     
     df["hour"] = df["timestamp"].dt.hour
     df["date"] = df["timestamp"].dt.date
     
     return df
 
def save_processed_data(df):
    
    folder = "processed_data"                     # folder name
    os.makedirs(folder, exist_ok=True)
    filename = "processed_data/weather_processed.csv"
    df.to_csv(filename, index=False)
    return filename
 
 