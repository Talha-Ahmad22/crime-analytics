import csv
import random
from datetime import datetime, timedelta

def generate_crime_data(filename, num_rows=1000):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['CASE NUMBER', 'DATE', 'BLOCK', 'PRIMARY TYPE', 'DISTRICT', 'ARREST', 'LATITUDE', 'LONGITUDE'])
        for i in range(num_rows):
            case_number = f"CASE{i:05d}"
            date = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d %H:%M:%S")
            block = f"0{random.randint(10, 99)}XX W SOME ST"
            primary_type = random.choice(['THEFT', 'BATTERY', 'CRIMINAL DAMAGE', 'NARCOTICS', 'ASSAULT'])
            district = str(random.randint(1, 25))
            arrest = random.choice(['Y', 'N'])
            latitude = round(random.uniform(41.6, 42.0), 5)
            longitude = round(random.uniform(-87.9, -87.5), 5)
            writer.writerow([case_number, date, block, primary_type, district, arrest, latitude, longitude])

def generate_police_stations(filename, num_rows=25):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['DISTRICT', 'DISTRICT NAME', 'ADDRESS', 'CITY', 'STATE', 'ZIP', 'PHONE', 'X COORDINATE', 'Y COORDINATE', 'LATITUDE', 'LONGITUDE'])
        for i in range(1, num_rows + 1):
            writer.writerow([str(i), f"District {i}", "123 Main St", "Chicago", "IL", "60601", "312-555-1234", "", "", round(random.uniform(41.6, 42.0), 5), round(random.uniform(-87.9, -87.5), 5)])

def generate_arrests(filename, num_rows=500):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['CB NO', 'CASE NUMBER', 'ARREST DATE', 'RACE', 'CHARGE 1 STATUTE', 'CHARGE 1 DESCRIPTION', 'CHARGE 1 TYPE', 'CHARGE 1 CLASS'])
        for i in range(num_rows):
            writer.writerow([f"CB{i}", f"CASE{random.randint(0, 1000):05d}", "2023-01-01", "W", "STATUTE1", "DESC1", "M", "A"])

def generate_violence(filename, num_rows=200):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['SEX', 'RACE', 'VICTIMIZATION FBI CD', 'INCIDENT FBI CD', 'HOMICIDE VICTIM', 'MONTH', 'DAY OF WEEK', 'CASE NUMBER', 'DATE', 'BLOCK', 'GUNSHOT INJURY I', 'ZIP CODE', 'WARD', 'COMMUNITY AREA', 'DISTRICT', 'BEAT', 'AGE'])
        for i in range(num_rows):
            writer.writerow(["M", "B", "01A", "01A", random.choice(["Y", "N"]), random.randint(1, 12), random.randint(1, 7), f"CASE{random.randint(0, 1000):05d}", "2023-01-01", "BLOCK", random.choice(["Y", "N"]), "60601", "1", str(random.randint(1, 77)), str(random.randint(1, 25)), "111", str(random.randint(15, 60))])

def generate_sex_offenders(filename, num_rows=100):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['LAST', 'FIRST', 'BLOCK', 'GENDER', 'RACE', 'BIRTH DATE', 'HEIGHT', 'WEIGHT', 'VICTIM MINOR'])
        for i in range(num_rows):
            writer.writerow(["DOE", "JOHN", "BLOCK", "M", "W", "1980-01-01", "509", "180", random.choice(["Y", "N"])])

if __name__ == "__main__":
    import os
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    generate_crime_data('crime.csv')
    generate_police_stations('police_stations.csv')
    generate_arrests('arrests.csv')
    generate_violence('violence.csv')
    generate_sex_offenders('sex_offenders.csv')
    print("Dummy datasets generated in current directory.")
