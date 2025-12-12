import requests
from datetime import datetime
import time
import numpy as np

URL = "http://localhost:8000/data"

# --- Configuration for Realistic Data Generation ---
TEMP_CONFIG = {"mean": 25, "std_dev": 0.2, "min": 10, "max": 40}
HUMIDITY_CONFIG = {"mean": 55, "std_dev": 0.5, "min": 20, "max": 90}
AIR_QUALITY_CONFIG = {"mean": 80, "std_dev": 2.0, "min": 0, "max": 300} # Represents a generic AQI
DEVICE_ID = "sim01"
# --- End of Configuration ---

# --- Initial State ---
# Start the simulation with values at their mean.
current_temp = TEMP_CONFIG["mean"]
current_humidity = HUMIDITY_CONFIG["mean"]
current_air_quality = AIR_QUALITY_CONFIG["mean"]
# --- End of Initial State ---

def generate_next_value(current_value: float, config: dict) -> float:
    """
    Generates the next sensor value by taking a small 'random walk' from the current value.
    This creates a smoother, more realistic time series.
    """
    # Generate a small, random step from a normal distribution centered at 0
    step = np.random.normal(loc=0, scale=config["std_dev"])
    
    # Add the step to the current value
    next_value = current_value + step
    
    # Ensure the value stays within the defined min/max bounds
    clipped_value = np.clip(next_value, config["min"], config["max"])
    
    return round(clipped_value, 2)

while True:
    # Update each sensor value based on its previous state
    current_temp = generate_next_value(current_temp, TEMP_CONFIG)
    current_humidity = generate_next_value(current_humidity, HUMIDITY_CONFIG)
    current_air_quality = generate_next_value(current_air_quality, AIR_QUALITY_CONFIG)

    data = {
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": current_temp,
        "humidity": current_humidity,
        "air_quality": current_air_quality,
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
