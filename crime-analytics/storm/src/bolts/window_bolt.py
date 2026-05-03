import time
import os
import yaml
from collections import defaultdict
from streamparse import Bolt

class WindowBolt(Bolt):
    outputs = ['district', 'window_count', 'timestamp']

    def initialize(self, conf, ctx):
        self.counts = defaultdict(list)
        
        config_path = '/topology/config/config.yaml' if os.path.exists('/topology/config/config.yaml') else '../../config/config.yaml'
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            
        self.window_size = config['storm']['window_size_sec']
        self.slide_interval = config['storm']['slide_interval_sec']
        self.last_slide_time = time.time()

    def process(self, tup):
        district = tup.values[0]
        current_time = time.time()
        
        # Add event to window
        self.counts[district].append(current_time)
        
        # Check if we need to slide
        if current_time - self.last_slide_time >= self.slide_interval:
            self._slide_window(current_time)
            self.last_slide_time = current_time

    def _slide_window(self, current_time):
        window_start = current_time - self.window_size
        
        for district in list(self.counts.keys()):
            # Filter events within the window
            self.counts[district] = [t for t in self.counts[district] if t >= window_start]
            
            count = len(self.counts[district])
            if count > 0:
                self.emit([district, count, current_time])
