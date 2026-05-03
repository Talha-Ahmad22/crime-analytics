import csv
import json
import time
import yaml
import os
from kafka import KafkaProducer

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def run_producer():
    config = load_config()
    broker = config['kafka']['broker']
    # Replace docker hostname with localhost when running from the host machine
    broker = broker.replace('kafka:9092', 'localhost:9092')
    topic = config['kafka']['topic']
    rate = config['kafka']['producer_rate_per_sec']
    delay = 1.0 / rate if rate > 0 else 0
    
    # In Docker, paths is relative to volume map, but script runs locally or in container
    # Let's use the explicit local path relative to this file for fallback
    csv_file_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'crime.csv')
    
    producer = KafkaProducer(
        bootstrap_servers=[broker],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    print(f"Starting Kafka producer. Topic: {topic}, Rate: {rate} rows/sec")

    try:
        with open(csv_file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Basic validation/cleaning
                try:
                    payload = {
                        "CASE NUMBER": row.get("CASE NUMBER", ""),
                        "DATE": row.get("DATE", ""),
                        "BLOCK": row.get("BLOCK", ""),
                        "PRIMARY TYPE": row.get("PRIMARY TYPE", ""),
                        "DISTRICT": row.get("DISTRICT", ""),
                        "ARREST": row.get("ARREST", ""),
                        "LATITUDE": float(row.get("LATITUDE")) if row.get("LATITUDE") else None,
                        "LONGITUDE": float(row.get("LONGITUDE")) if row.get("LONGITUDE") else None
                    }
                    producer.send(topic, payload)
                    print(f"Sent: {payload['CASE NUMBER']}")
                    time.sleep(delay)
                except Exception as e:
                    print(f"Error processing row: {e}")
    except FileNotFoundError:
        print(f"Error: Could not find {csv_file_path}")
    except Exception as e:
        print(f"Producer error: {e}")
    finally:
        producer.flush()
        producer.close()

if __name__ == "__main__":
    run_producer()
