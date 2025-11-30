from fastapi import FastAPI, Query
from schemas import SensorData
from db import insert_sensor_data, get_latest_records

app = FastAPI()

@app.post("/data")
def create_sensor_data(data: SensorData):
    data_dict = data.dict()
    inserted_id = insert_sensor_data(data_dict)
    return {"message": "Data inserted successfully", "inserted_id": str(inserted_id)}

@app.get("/latest")
def read_latest_records(limit: int = Query(10, ge=1, le=1000)):
    records = get_latest_records(limit)
    return records
