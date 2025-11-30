import requests
import json
from datetime import datetime
import random
import time

URL = "http://localhost:8000/data"

while True:
    data = {
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 80), 2),
        "air_quality": round(random.uniform(10, 150), 2),
        "device_id": "sim01"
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
