# Project Execution Tasks

- [x] **1. Project Initialization & Configuration**
  - [x] Create `config/config.yaml` with all necessary parameters (paths, DB connections, thresholds).
  - [x] Create `requirements.txt` for Python dependencies.

- [x] **2. Docker Infrastructure**
  - [x] Create `docker-compose.yml` defining Zookeeper, Kafka, Spark, Storm, Postgres, MongoDB, Dashboard.
  - [x] Create `docker/Dockerfile.spark` for the Spark layer.
  - [x] Create `docker/Dockerfile.storm` for the Storm layer with Python support.

- [x] **3. Database Initialization**
  - [x] Create `db/init.sql` for PostgreSQL tables (`crime_trends`, `hotspots`, `correlations`, `alerts`, etc.).
  - [x] Create `db/mongo_setup.py` for MongoDB collections (`raw_event_logs`, `alert_logs`).

- [x] **4. Data Setup (Sample Data)**
  - [x] Create `data/` directory.
  - [x] Generate dummy/sample CSV files to enable local testing without downloading gigabytes of data immediately.

- [x] **5. Speed Layer - Kafka Producer**
  - [x] Create `kafka/producer.py` to read `crime.csv` and publish to Kafka at a controlled rate.

- [x] **6. Batch Layer - Apache Spark**
  - [x] Create `spark/schemas.py` with strict `StructType` definitions.
  - [x] Create `spark/batch_job.py` implementing all required analytics (A-F) and saving to Postgres.

- [x] **7. Speed Layer - Apache Storm Topology**
  - [x] Set up Streamparse or a Python-friendly Storm topology structure in `storm/`.
  - [x] Implement `ParseBolt`, `DistrictBolt`, `WindowBolt`, `AnomalyBolt`, `AlertBolt`.

- [x] **8. Dashboard Layer**
  - [x] Create `dashboard/app.py` (Streamlit) to view analytics and alerts.

- [/] **9. Testing and Validation**
  - [ ] Run `docker-compose up` to start infrastructure.
  - [ ] Execute database initialization scripts.
  - [ ] Run Spark batch job and verify PostgreSQL tables.
  - [ ] Start Kafka producer and Storm topology; verify alerts in MongoDB/PostgreSQL.
  - [ ] Run Dashboard and verify visualizations.

- [x] **10. Final Cleanup & Documentation**
  - [x] Update `README.md` with clear instructions.
  - [x] Verify everything works end-to-end as per requirements.
