# Real-Time Crime Analytics & Intelligent Alert System Implementation Plan

This plan outlines the design and implementation of a Lambda Architecture big data project processing Chicago public safety datasets. It utilizes Spark for batch processing, Kafka & Storm for real-time streaming, and PostgreSQL & MongoDB for serving.

## User Review Required
> [!IMPORTANT]
> **Apache Storm with Python**: The assignment requests Apache Storm for the streaming layer and Python for bolt logic. Native Python support in Storm is typically achieved via the `streamparse` library or Storm's multi-lang protocol. To ensure maximum compatibility and stability within a Docker environment, I plan to use the `streamparse` framework, which allows defining spouts and bolts in Python, or a lightweight Java topology that invokes Python bolts. I will use `streamparse` for simplicity if you agree, or I can use a standard Java topology with Python multi-lang bolts. *I will proceed with Streamparse/Python unless advised otherwise.*

> [!WARNING]
> **Data Volumes**: The datasets (especially Crime Data) can be quite large. The plan includes a `data/` directory where you will need to place your CSV files. The Docker configuration will volume-mount this directory. 

## Open Questions
- Do you have a preference for the Storm Python integration method (`streamparse` vs native multi-lang Java wrapper)?
- Do you want dummy/sample CSV files generated to verify the pipeline immediately, or will you supply your own full datasets before testing?

## Proposed Changes

### Configuration
#### [NEW] `config/config.yaml`
Centralized configuration for Kafka, database connections, thresholds, and file paths.

### Docker Infrastructure
#### [NEW] `docker-compose.yml`
Defines services for Zookeeper, Kafka, Spark master/worker, Storm nimbus/supervisor/ui, PostgreSQL, MongoDB, and the Streamlit dashboard.
#### [NEW] `docker/Dockerfile.spark`
Custom Spark image with PySpark, PostgreSQL JDBC driver, and MongoDB connector.
#### [NEW] `docker/Dockerfile.storm`
Custom Storm image with Python installed to support Python-based bolts.

### Databases (Serving Layer)
#### [NEW] `db/init.sql`
PostgreSQL initialization script to create tables for trends, arrest rates, violence, hotspots, correlations, and alerts.
#### [NEW] `db/mongo_setup.py`
Script to initialize MongoDB collections for raw logs and alerts.

### Batch Layer (Spark)
#### [NEW] `spark/schemas.py`
Explicit PySpark `StructType` definitions for the five datasets.
#### [NEW] `spark/batch_job.py`
Main Spark script executing:
- Data ingestion and cleaning.
- A. Crime Trend Analysis
- B. Arrest Rate Analysis
- C. Violence Analysis
- D. Sex Offender Proximity Analysis
- E. Geospatial Hotspot Detection (K-Means)
- F. Cross-Dataset Correlation
Results written to PostgreSQL via JDBC.

### Speed Layer (Kafka & Storm)
#### [NEW] `kafka/producer.py`
Python Kafka producer simulating a live stream by replaying `crime.csv` row-by-row based on the configured rate.
#### [NEW] `storm/src/bolts/...`
Python implementations for:
- ParseBolt
- DistrictBolt
- WindowBolt
- AnomalyBolt
- AlertBolt (writes to Postgres & Mongo)
#### [NEW] `storm/project.clj` or `topologies/`
Storm topology definition linking the Kafka spout and the Python bolts.

### Dashboard
#### [NEW] `dashboard/app.py`
Streamlit application connecting to PostgreSQL and MongoDB to display live alerts, trends, and hotspots.

### Documentation & Setup
#### [NEW] `README.md`
Detailed instructions on `docker-compose up`, placing data, running the batch job, starting the Kafka producer, deploying the Storm topology, and accessing the dashboard.
#### [NEW] `requirements.txt`
Python dependencies for local testing and dashboard.

## Verification Plan

### Automated/Manual Testing
- **Infrastructure**: Run `docker-compose up -d` and verify all containers start and remain healthy.
- **Databases**: Check Postgres and Mongo ports are accessible and schemas are initialized.
- **Batch Pipeline**: Run `spark-submit spark/batch_job.py` (with sample data) and verify tables in Postgres are populated.
- **Streaming Pipeline**: 
  1. Start `kafka/producer.py`.
  2. Deploy Storm topology.
  3. Verify `alerts` appear in both MongoDB and PostgreSQL.
- **Dashboard**: Access Streamlit on `localhost:8501` to view populated charts and alerts.
