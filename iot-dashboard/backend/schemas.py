from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SensorData(BaseModel):
    timestamp: datetime
    device_id: str
    temperature: float
    humidity: Optional[float] = None
    air_quality: Optional[float] = None
    luminosity: Optional[float] = None


