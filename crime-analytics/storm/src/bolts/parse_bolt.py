import json
from streamparse import Bolt

class ParseBolt(Bolt):
    outputs = ['case_number', 'date', 'block', 'primary_type', 'district', 'arrest', 'latitude', 'longitude']

    def process(self, tup):
        try:
            msg = json.loads(tup.values[0])
            
            # Validate required fields
            required_fields = ["CASE NUMBER", "DATE", "BLOCK", "PRIMARY TYPE", "DISTRICT", "ARREST", "LATITUDE", "LONGITUDE"]
            
            if all(field in msg for field in required_fields) and msg["DISTRICT"]:
                self.emit([
                    msg["CASE NUMBER"],
                    msg["DATE"],
                    msg["BLOCK"],
                    msg["PRIMARY TYPE"],
                    str(msg["DISTRICT"]),
                    msg["ARREST"],
                    msg["LATITUDE"],
                    msg["LONGITUDE"]
                ])
            else:
                self.logger.error(f"Malformed message: {msg}")
        except Exception as e:
            self.logger.error(f"Parse error: {e}, tuple: {tup}")
