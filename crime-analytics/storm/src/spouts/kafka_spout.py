import json
import yaml
import os
from kafka import KafkaConsumer
from streamparse import Spout

class CrimeKafkaSpout(Spout):
    outputs = ['message_json']

    def initialize(self, stormconf, context):
        config_path = '/topology/config/config.yaml' if os.path.exists('/topology/config/config.yaml') else '../../config/config.yaml'
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            
        broker = config['kafka']['broker']
        topic = config['kafka']['topic']
        
        self.consumer = KafkaConsumer(
            topic,
            bootstrap_servers=[broker],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='latest'
        )

    def next_tuple(self):
        # Non-blocking poll
        records = self.consumer.poll(timeout_ms=100, max_records=1)
        for topic_partition, messages in records.items():
            for message in messages:
                self.emit([json.dumps(message.value)])
