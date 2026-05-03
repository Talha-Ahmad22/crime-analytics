import os
import yaml
from streamparse import Bolt

class AnomalyBolt(Bolt):
    outputs = ['district', 'window_count', 'threshold', 'timestamp']

    def initialize(self, conf, ctx):
        config_path = '/topology/config/config.yaml' if os.path.exists('/topology/config/config.yaml') else '../../config/config.yaml'
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            
        self.threshold = config['storm']['anomaly_threshold']

    def process(self, tup):
        district = tup.values[0]
        window_count = tup.values[1]
        timestamp = tup.values[2]
        
        if window_count > self.threshold:
            self.emit([district, window_count, self.threshold, timestamp])
            self.logger.warning(f"Anomaly detected! District {district}: {window_count} events (Threshold: {self.threshold})")
