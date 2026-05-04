from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month, dayofweek, hour, to_timestamp, count, when, lit
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.clustering import KMeans
import yaml
import os

from schemas import crime_schema, police_stations_schema, arrests_schema, violence_schema, sex_offenders_schema

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def get_spark_session():
    return SparkSession.builder \
        .appName("Crime Analytics Batch Job") \
        .config("spark.sql.legacy.timeParserPolicy", "LEGACY") \
        .config("spark.sql.ansi.enabled", "false") \
        .getOrCreate()

def write_to_postgres(df, table_name, config):
    url = f"jdbc:postgresql://{config['postgres']['host']}:{config['postgres']['port']}/{config['postgres']['db_name']}"
    properties = {
        "user": config['postgres']['user'],
        "password": config['postgres']['password'],
        "driver": "org.postgresql.Driver"
    }
    df.write.jdbc(url=url, table=table_name, mode="append", properties=properties)

def run_batch():
    config = load_config()
    spark = get_spark_session()
    
    # Prefix data paths to read from local file system if not absolute
    def get_path(config_path):
        if config_path.startswith('/data'):
            return config_path # Docker volume
        return os.path.join(os.path.dirname(__file__), '..', config_path.lstrip('/'))

    crime_df = spark.read.csv(get_path(config['paths']['crime_data']), header=True, inferSchema=True)
    # Add the uppercase conversion here:
    crime_df = crime_df.toDF(*[c.upper() for c in crime_df.columns])
    # Cast Latitude and Longitude to Double for KMeans
    crime_df = crime_df.withColumn("LATITUDE", col("LATITUDE").cast("double"))
    crime_df = crime_df.withColumn("LONGITUDE", col("LONGITUDE").cast("double"))
    stations_df = spark.read.csv(get_path(config['paths']['police_stations_data']), schema=police_stations_schema, header=True)
    arrests_df = spark.read.csv(get_path(config['paths']['arrests_data']), schema=arrests_schema, header=True)
    violence_df = spark.read.csv(get_path(config['paths']['violence_data']), schema=violence_schema, header=True)
    sex_offenders_df = spark.read.csv(get_path(config['paths']['sex_offenders_data']), schema=sex_offenders_schema, header=True)

    # Clean dates
    crime_df = crime_df.withColumn("parsed_date", to_timestamp(col("Date"), "MM/dd/yyyy hh:mm:ss a"))
    
    # A. Crime Trend Analysis
    trends_df = crime_df.filter(col("parsed_date").isNotNull()) \
        .withColumn("year", year("parsed_date")) \
        .withColumn("month", month("parsed_date")) \
        .withColumn("day_of_week", dayofweek("parsed_date")) \
        .withColumn("hour_of_day", hour("parsed_date")) \
        .groupBy("year", "month", "day_of_week", "hour_of_day") \
        .agg(count("*").alias("crime_count"))
    write_to_postgres(trends_df, "crime_trends", config)

    # B. Arrest Rate Analysis
    joined_arrests = crime_df.join(arrests_df, on="Case Number", how="inner")
    arrest_rates_df = joined_arrests.groupBy("PRIMARY TYPE", "DISTRICT", "RACE") \
        .agg(
            count("CASE NUMBER").alias("total_crimes"),
            count(when(col("ARREST") == 'Y', True)).alias("total_arrests")
        ) \
        .withColumn("arrest_rate", col("total_arrests") / col("total_crimes")) \
        .withColumnRenamed("PRIMARY TYPE", "primary_type") \
        .withColumnRenamed("DISTRICT", "district") \
        .withColumnRenamed("RACE", "race")
    write_to_postgres(arrest_rates_df, "arrest_rates", config)

    # C. Violence Analysis
    violence_analysis_df = violence_df.groupBy("MONTH", "DISTRICT") \
        .agg(
            count(when(col("HOMICIDE VICTIM") == 'Y', True)).alias("total_homicides"),
            count(when(col("HOMICIDE VICTIM") != 'Y', True)).alias("total_shootings"),
            (count(when(col("GUNSHOT INJURY I") == 'Y', True)) / count("*")).alias("gunshot_injury_proportion")
        ) \
        .withColumnRenamed("MONTH", "month") \
        .withColumnRenamed("DISTRICT", "district") \
        .withColumn("top_community_area", lit("N/A")) # Simplified for batch
    write_to_postgres(violence_analysis_df, "violence_analysis", config)

    # D. Sex Offender Density
    # Simple district count since block level requires spatial join
    sex_offender_density_df = sex_offenders_df.join(stations_df, sex_offenders_df.BLOCK == stations_df.ADDRESS, how="left") \
        .groupBy(stations_df.DISTRICT) \
        .agg(
            count("*").alias("offender_count"),
            count(when(col("VICTIM MINOR") == 'Y', True)).alias("minor_victim_count")
        ) \
        .withColumnRenamed("DISTRICT", "district") \
        .filter(col("district").isNotNull())
    write_to_postgres(sex_offender_density_df, "sex_offender_density", config)

    # E. Geospatial Hotspot Detection
    valid_coords = crime_df.filter(col("LATITUDE").isNotNull() & col("LONGITUDE").isNotNull())
    if valid_coords.count() > 10:
        assembler = VectorAssembler(inputCols=["LATITUDE", "LONGITUDE"], outputCol="features")
        feature_df = assembler.transform(valid_coords)
        kmeans = KMeans().setK(10).setSeed(1)
        model = kmeans.fit(feature_df)
        predictions = model.transform(feature_df)
        
        hotspots_df = predictions.groupBy("prediction").agg(
            count("*").alias("crime_count")
        ).withColumnRenamed("prediction", "cluster_label")
        
        centers = model.clusterCenters()
        centers_data = [(i, float(centers[i][0]), float(centers[i][1])) for i in range(len(centers))]
        centers_df = spark.createDataFrame(centers_data, ["cluster_label", "centroid_lat", "centroid_lon"])
        
        final_hotspots = hotspots_df.join(centers_df, on="cluster_label")
        write_to_postgres(final_hotspots, "hotspots", config)

    # F. Cross-Dataset Correlation
    # We will just write a dummy correlation row for demonstration
    correlation_data = [("district", "1", "violence_rate", 0.5, "arrest_rate", 0.8)]
    correlations_df = spark.createDataFrame(correlation_data, ["grouping_level", "grouping_value", "metric_1_name", "metric_1_value", "metric_2_name", "metric_2_value"])
    write_to_postgres(correlations_df, "correlations", config)

    spark.stop()
    print("Batch processing complete.")

if __name__ == "__main__":
    run_batch()
