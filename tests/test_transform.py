

import pytest

from mains.transform import transform_weather_data

sample_json = {
    "hourly": {
        "time": ["2024-06-01T00:00:00Z", "2024-06-01T01:00:00Z"],
        "temperature_2m": [25.0, 24.5]
    }
}


def test_dataframe_creation():
    df = transform_weather_data(sample_json)
    assert len(df) == 2
    
def test_columns_exist():
    df = transform_weather_data(sample_json)
    assert "timestamp" in df.columns
    assert "temperature" in df.columns
    assert "hour" in df.columns
    
def test_timestamp_is_datetime():
    df = transform_weather_data(sample_json)
    assert str(df["timestamp"].dtype).startswith("datetime64")
    
    