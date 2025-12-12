import requests
from datetime import datetime
import time
import numpy as np

URL = "http://localhost:8000/data"

# --- Configuration for Realistic Data Generation ---
# Using normal distribution to simulate more realistic sensor data
# (values tend to cluster around a mean)
TEMP_CONFIG = {"mean": 25, "std_dev": 5, "min": 10, "max": 40}
HUMIDITY_CONFIG = {"mean": 55, "std_dev": 15, "min": 20, "max": 90}
AIR_QUALITY_CONFIG = {"mean": 80, "std_dev": 40, "min": 0, "max": 300} # Represents a generic AQI
DEVICE_ID = "sim01"
# --- End of Configuration ---

def generate_sensor_value(config: dict) -> float:
    """Generates a single sensor value from a normal distribution and clips it to a min/max range."""
    value = np.random.normal(loc=config["mean"], scale=config["std_dev"])
    clipped_value = np.clip(value, config["min"], config["max"])
    return round(clipped_value, 2)

while True:
    data = {
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": generate_sensor_value(TEMP_CONFIG),
        "humidity": generate_sensor_value(HUMIDITY_CONFIG),
        "air_quality": generate_sensor_value(AIR_QUALITY_CONFIG),
        "device_id": DEVICE_ID
    }

    try:
        response = requests.post(URL, json=data)
        if response.status_code == 200:
            print(f"Successfully sent data: {data}")
        else:
            print(f"Failed to send data. Status code: {response.status_code}, Response: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error sending data: {e}")

    time.sleep(2)

