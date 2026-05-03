# Real-Time Crime Analytics & Intelligent Alert System

This is a Big Data project using a Lambda Architecture (Spark for batch, Kafka+Storm for streaming, PostgreSQL+MongoDB for serving).

## Prerequisites
- Docker Desktop
- Python 3.9+
- Docker Compose

## Setup & Running

1. **Start Infrastructure**:
   ```bash
   docker-compose up -d
   ```
   This starts Zookeeper, Kafka, Spark Master, Spark Worker, Storm Nimbus, Supervisor, Storm UI, PostgreSQL, MongoDB, and the Streamlit Dashboard.

2. **Database Initialization**:
   PostgreSQL tables are auto-initialized by `db/init.sql` on first start.
   To initialize MongoDB collections, run (locally or in a container):
   ```bash
   pip install -r requirements.txt
   python db/mongo_setup.py
   ```

3. **Generate/Provide Data**:
   If you haven't supplied the large dataset files in the `data/` directory, you can generate dummy datasets:
   ```bash
   cd data
   python generate_dummy_data.py
   ```

4. **Run Batch Pipeline**:
   You can run the Spark job by submitting it to the master node inside the Spark master container:
   ```bash
   docker exec -it crime-analytics-spark-master-1 spark-submit \
     --jars /opt/spark-jars/postgresql-42.6.0.jar \
     /app/spark/batch_job.py
   ```

5. **Start Real-time Pipeline (Kafka Producer)**:
   In a separate terminal, start simulating crime data stream:
   ```bash
   python kafka/producer.py
   ```

6. **Submit Storm Topology**:
   You can use sparse to submit the topology:
   ```bash
   sparse submit
   ```

7. **Dashboard**:
   Access the Streamlit dashboard at http://localhost:8501

## Academic Integrity
*Include your AI disclosure here if required.*
