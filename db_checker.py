from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
    client.admin.command('ismaster')
    db = client['iot_dashboard']
    collection = db['sensor_data']
    latest_records = list(collection.find().sort("timestamp", -1).limit(5))
    if latest_records:
        print("Successfully retrieved latest records from the database:")
        for record in latest_records:
            print(record)
    else:
        print("Connection to the database was successful, but the collection is currently empty. Data should appear shortly.")
except Exception as e:
    print(f"An error occurred while connecting to or querying the database: {e}")
