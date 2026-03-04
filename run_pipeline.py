
from mains.ingest import fetch_weather, save_raw_data

from mains.transform import transform_weather_data, save_processed_data


def run():
    raw = fetch_weather()
    save_raw_data(raw)
    
    df = transform_weather_data(raw)
    save_processed_data(df)
    
    print("Opspulse pipeline executed successfully.")
   
 
if __name__ == "__main__":
    run()
    
    