import pymongo
import yaml
import os

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def setup_mongo():
    config = load_config()
    uri = config['mongodb']['uri']
    # Replace docker hostname with localhost when running from the host machine
    uri = uri.replace('mongodb://mongo:27017', 'mongodb://localhost:27017')
    db_name = config['mongodb']['db_name']

    client = pymongo.MongoClient(uri)
    db = client[db_name]

    # Create collections if they don't exist
    if "raw_event_logs" not in db.list_collection_names():
        db.create_collection("raw_event_logs")
        print("Created collection: raw_event_logs")

    if "alert_logs" not in db.list_collection_names():
        db.create_collection("alert_logs")
        print("Created collection: alert_logs")

    print("MongoDB setup complete.")

if __name__ == "__main__":
    setup_mongo()
