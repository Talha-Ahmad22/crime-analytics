from streamparse import Grouping, Topology
from spouts.kafka_spout import CrimeKafkaSpout
from bolts.parse_bolt import ParseBolt
from bolts.district_bolt import DistrictBolt
from bolts.window_bolt import WindowBolt
from bolts.anomaly_bolt import AnomalyBolt
from bolts.alert_bolt import AlertBolt

class CrimeTopology(Topology):
    crime_spout = CrimeKafkaSpout.spec()
    
    parse_bolt = ParseBolt.spec(inputs={crime_spout: Grouping.SHUFFLE})
    
    district_bolt = DistrictBolt.spec(inputs={parse_bolt: Grouping.SHUFFLE})
    
    window_bolt = WindowBolt.spec(inputs={district_bolt: Grouping.fields("district")})
    
    anomaly_bolt = AnomalyBolt.spec(inputs={window_bolt: Grouping.fields("district")})
    
    alert_bolt = AlertBolt.spec(inputs={anomaly_bolt: Grouping.SHUFFLE})
