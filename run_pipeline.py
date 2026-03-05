
from mains.ingest import fetch_weather, save_raw_data
from mains.transform import transform_weather_data, save_processed_data
import logging 

def run():
    raw = fetch_weather()
    save_raw_data(raw)
    
    df = transform_weather_data(raw)
    save_processed_data(df)
    
    print("Opspulse pipeline executed successfully.")
   
logging.basicConfig(
    filename = "pipeline.log",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
) 

def main():
    logging.info("Pipeline execution started.")
    raw_data = fetch_weather()
    logging.info("Data fetched successfully.")
    
    save_raw_data(raw_data)
    logging.info("Raw data saved successfully.")
    
    df = transform_weather_data(raw_data)
    logging.info("Data transformed successfully.")
    
    save_processed_data(df)
    logging.info("Processed data saved successfully.")  
    
    logging.info("Pipeline execution completed successfully.")
    
   
 
if __name__ == "__main__":
    run()
    main()
    
    