from pydantic import BaseModel
from datetime import datetime

class SensorData(BaseModel):
    timestamp: datetime
    temperature: float
    humidity: float
    air_quality: float
    device_id: str = 'sim01'
