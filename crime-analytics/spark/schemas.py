from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, TimestampType

crime_schema = StructType([
    StructField("CASE NUMBER", StringType(), True),
    StructField("DATE", StringType(), True),
    StructField("BLOCK", StringType(), True),
    StructField("PRIMARY TYPE", StringType(), True),
    StructField("DISTRICT", StringType(), True),
    StructField("ARREST", StringType(), True),
    StructField("LATITUDE", DoubleType(), True),
    StructField("LONGITUDE", DoubleType(), True)
])

police_stations_schema = StructType([
    StructField("DISTRICT", StringType(), True),
    StructField("DISTRICT NAME", StringType(), True),
    StructField("ADDRESS", StringType(), True),
    StructField("CITY", StringType(), True),
    StructField("STATE", StringType(), True),
    StructField("ZIP", StringType(), True),
    StructField("PHONE", StringType(), True),
    StructField("X COORDINATE", StringType(), True),
    StructField("Y COORDINATE", StringType(), True),
    StructField("LATITUDE", DoubleType(), True),
    StructField("LONGITUDE", DoubleType(), True)
])

arrests_schema = StructType([
    StructField("CB NO", StringType(), True),
    StructField("CASE NUMBER", StringType(), True),
    StructField("ARREST DATE", StringType(), True),
    StructField("RACE", StringType(), True),
    StructField("CHARGE 1 STATUTE", StringType(), True),
    StructField("CHARGE 1 DESCRIPTION", StringType(), True),
    StructField("CHARGE 1 TYPE", StringType(), True),
    StructField("CHARGE 1 CLASS", StringType(), True)
])

violence_schema = StructType([
    StructField("SEX", StringType(), True),
    StructField("RACE", StringType(), True),
    StructField("VICTIMIZATION FBI CD", StringType(), True),
    StructField("INCIDENT FBI CD", StringType(), True),
    StructField("HOMICIDE VICTIM", StringType(), True),
    StructField("MONTH", IntegerType(), True),
    StructField("DAY OF WEEK", IntegerType(), True),
    StructField("CASE NUMBER", StringType(), True),
    StructField("DATE", StringType(), True),
    StructField("BLOCK", StringType(), True),
    StructField("GUNSHOT INJURY I", StringType(), True),
    StructField("ZIP CODE", StringType(), True),
    StructField("WARD", StringType(), True),
    StructField("COMMUNITY AREA", StringType(), True),
    StructField("DISTRICT", StringType(), True),
    StructField("BEAT", StringType(), True),
    StructField("AGE", StringType(), True)
])

sex_offenders_schema = StructType([
    StructField("LAST", StringType(), True),
    StructField("FIRST", StringType(), True),
    StructField("BLOCK", StringType(), True),
    StructField("GENDER", StringType(), True),
    StructField("RACE", StringType(), True),
    StructField("BIRTH DATE", StringType(), True),
    StructField("HEIGHT", StringType(), True),
    StructField("WEIGHT", StringType(), True),
    StructField("VICTIM MINOR", StringType(), True)
])
