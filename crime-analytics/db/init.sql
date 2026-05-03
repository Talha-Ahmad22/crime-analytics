-- db/init.sql

CREATE TABLE IF NOT EXISTS crime_trends (
    id SERIAL PRIMARY KEY,
    year INT,
    month INT,
    day_of_week INT,
    hour_of_day INT,
    crime_count INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS arrest_rates (
    id SERIAL PRIMARY KEY,
    primary_type VARCHAR(255),
    district VARCHAR(50),
    race VARCHAR(50),
    total_crimes INT,
    total_arrests INT,
    arrest_rate FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS violence_analysis (
    id SERIAL PRIMARY KEY,
    month INT,
    district VARCHAR(50),
    total_homicides INT,
    total_shootings INT,
    gunshot_injury_proportion FLOAT,
    top_community_area VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sex_offender_density (
    id SERIAL PRIMARY KEY,
    district VARCHAR(50),
    offender_count INT,
    minor_victim_count INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hotspots (
    id SERIAL PRIMARY KEY,
    cluster_label INT,
    centroid_lat FLOAT,
    centroid_lon FLOAT,
    crime_count INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS correlations (
    id SERIAL PRIMARY KEY,
    grouping_level VARCHAR(50),
    grouping_value VARCHAR(100),
    metric_1_name VARCHAR(50),
    metric_1_value FLOAT,
    metric_2_name VARCHAR(50),
    metric_2_value FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    district VARCHAR(50),
    alert_timestamp TIMESTAMP,
    event_count INT,
    threshold INT,
    severity_level VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
