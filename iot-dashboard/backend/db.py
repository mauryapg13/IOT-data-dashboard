from pymongo import MongoClient

# Connect to local MongoDB (default)
client = MongoClient("mongodb://localhost:27017/")
db = client['iot_dashboard']
collection = db['sensor_data']

def insert_sensor_data(data: dict):
    return collection.insert_one(data).inserted_id

def get_latest_records(limit: int = 10):
    records = list(collection.find().sort("timestamp", -1).limit(limit))
    for record in records:
        if '_id' in record:
            record['_id'] = str(record['_id'])
    return records
