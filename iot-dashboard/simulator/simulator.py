import requests
from datetime import datetime
import time
import numpy as np
import math
import threading
import random

URL = "http://localhost:8000/data"

# --- Sensor Configurations ---
TEMP_CONFIG = {"name": "temperature", "mean": 25, "std_dev": 0.2, "min": 10, "max": 40}
HUMIDITY_CONFIG = {"name": "humidity", "mean": 55, "std_dev": 0.5, "min": 20, "max": 90}
AIR_QUALITY_CONFIG = {"name": "air_quality", "mean": 80, "std_dev": 2.0, "min": 0, "max": 300}
LUMINOSITY_CONFIG = {"name": "luminosity", "std_dev": 25, "min": 0, "max": 1200}
# --- End of Sensor Configurations ---

class Device:
    def __init__(self, device_id: str, sensors: list, interval_seconds: int = 2):
        self.device_id = device_id
        self.sensors = {sensor["name"]: sensor for sensor in sensors}
        self.interval = interval_seconds
        self.state = {name: config.get("mean", config.get("min", 0)) for name, config in self.sensors.items()}

    def get_next_value(self, sensor_name: str):
        config = self.sensors[sensor_name]
        
        if sensor_name == "luminosity":
            now = datetime.utcnow()
            time_radian = (now.hour + now.minute/60 - 6) * (2 * math.pi) / 24
            cycle = (math.sin(time_radian) + 1) / 2
            base_luminosity = config["min"] + (config["max"] - config["min"]) * cycle
            noisy_luminosity = np.random.normal(loc=base_luminosity, scale=config["std_dev"])
            self.state[sensor_name] = round(np.clip(noisy_luminosity, config["min"], config["max"]), 2)
        else:
            step = np.random.normal(loc=0, scale=config["std_dev"])
            next_value = self.state[sensor_name] + step
            self.state[sensor_name] = round(np.clip(next_value, config["min"], config["max"]), 2)
            
        return self.state[sensor_name]

    def get_data_payload(self) -> dict:
        payload = {"timestamp": datetime.utcnow().isoformat(), "device_id": self.device_id}
        for sensor_name in self.sensors:
            payload[sensor_name] = self.get_next_value(sensor_name)
        return payload

def send_data(device: Device):
    while True:
        data = device.get_data_payload()
        try:
            response = requests.post(URL, json=data)
            if response.status_code == 200:
                print(f"Successfully sent data from {device.device_id}: {data}")
            else:
                print(f"Failed to send data from {device.device_id}. Status: {response.status_code}, Response: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"Error sending data from {device.device_id}: {e}")
        
        # Add a small random jitter to the sleep time to avoid simultaneous requests
        time.sleep(device.interval + random.uniform(-0.5, 0.5))

if __name__ == "__main__":
    # --- Device Definitions ---
    device1 = Device(
        device_id="sim01",
        sensors=[TEMP_CONFIG, HUMIDITY_CONFIG, AIR_QUALITY_CONFIG],
        interval_seconds=2
    )
    
    device2 = Device(
        device_id="sim02",
        sensors=[TEMP_CONFIG, LUMINOSITY_CONFIG],
        interval_seconds=3 # Send data at a different interval
    )
    # --- End of Device Definitions ---

    # --- Start Simulation Threads ---
    thread1 = threading.Thread(target=send_data, args=(device1,))
    thread2 = threading.Thread(target=send_data, args=(device2,))
    
    thread1.start()
    thread2.start()
    
    thread1.join()
    thread2.join()
    # --- End of Simulation Threads ---
