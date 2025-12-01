from pymongo import MongoClient

# Connect to local MongoDB (default)
client = MongoClient("mongodb://localhost:27017/")
db = client['iot_dashboard']
collection = db['sensor_data']

# Drop the collection
collection.drop()

print("Successfully cleared the 'sensor_data' collection from the 'iot_dashboard' database.")
