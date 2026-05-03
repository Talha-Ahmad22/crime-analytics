from streamparse import Bolt

class DistrictBolt(Bolt):
    outputs = ['district', 'case_number', 'timestamp']

    def process(self, tup):
        case_number = tup.values[0]
        date = tup.values[1]
        district = tup.values[4]
        
        self.emit([district, case_number, date])
