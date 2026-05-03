import os
import yaml
import time
from datetime import datetime
import psycopg2
from pymongo import MongoClient
from streamparse import Bolt

class AlertBolt(Bolt):

    def initialize(self, conf, ctx):
        config_path = '/topology/config/config.yaml' if os.path.exists('/topology/config/config.yaml') else '../../config/config.yaml'
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            
        # MongoDB Connection
        self.mongo_client = MongoClient(config['mongodb']['uri'])
        self.mongo_db = self.mongo_client[config['mongodb']['db_name']]
        self.alert_col = self.mongo_db['alert_logs']
        
        # PostgreSQL Connection
        self.pg_conn = psycopg2.connect(
            host=config['postgres']['host'],
            port=config['postgres']['port'],
            database=config['postgres']['db_name'],
            user=config['postgres']['user'],
            password=config['postgres']['password']
        )
        self.pg_conn.autocommit = True

    def process(self, tup):
        district = tup.values[0]
        window_count = tup.values[1]
        threshold = tup.values[2]
        timestamp = tup.values[3]
        
        dt_object = datetime.fromtimestamp(timestamp)
        severity = "HIGH" if window_count > threshold * 2 else "MEDIUM"
        
        # Write to MongoDB
        alert_doc = {
            "district": district,
            "timestamp": dt_object,
            "event_count": window_count,
            "threshold": threshold,
            "severity_level": severity,
            "raw_timestamp": timestamp
        }
        self.alert_col.insert_one(alert_doc)
        
        # Write to PostgreSQL
        try:
            with self.pg_conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO alerts (district, alert_timestamp, event_count, threshold, severity_level)
                    VALUES (%s, %s, %s, %s, %s)
                """, (district, dt_object, window_count, threshold, severity))
        except Exception as e:
            self.logger.error(f"PostgreSQL error: {e}")
