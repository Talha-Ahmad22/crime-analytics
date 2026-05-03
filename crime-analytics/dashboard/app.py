import streamlit as st
import pandas as pd
import psycopg2
from pymongo import MongoClient
import yaml
import os

st.set_page_config(page_title="Crime Analytics Dashboard", layout="wide")

@st.cache_resource
def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def get_pg_connection():
    config = load_config()
    try:
        return psycopg2.connect(
            host=config['postgres']['host'],
            port=config['postgres']['port'],
            database=config['postgres']['db_name'],
            user=config['postgres']['user'],
            password=config['postgres']['password']
        )
    except Exception as e:
        st.error(f"PostgreSQL connection error: {e}")
        return None

def get_mongo_collection():
    config = load_config()
    try:
        client = MongoClient(config['mongodb']['uri'])
        db = client[config['mongodb']['db_name']]
        return db['alert_logs']
    except Exception as e:
        st.error(f"MongoDB connection error: {e}")
        return None

st.title("Real-Time Crime Analytics & Intelligent Alert System")

st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Live Alerts", "Crime Trends", "Hotspots"])

if page == "Live Alerts":
    st.header("Live Alerts")
    
    if st.button("Refresh Alerts"):
        st.rerun()

    conn = get_pg_connection()
    if conn:
        try:
            alerts_df = pd.read_sql("SELECT * FROM alerts ORDER BY alert_timestamp DESC LIMIT 20", conn)
            st.dataframe(alerts_df)
        except Exception as e:
            st.warning("No alerts found or table not created yet.")
        conn.close()

elif page == "Crime Trends":
    st.header("Crime Trends")
    conn = get_pg_connection()
    if conn:
        try:
            trends_df = pd.read_sql("SELECT * FROM crime_trends", conn)
            if not trends_df.empty:
                st.write("### Crime Trend Overview")
                st.dataframe(trends_df.head(50))
                
                # Simple chart
                st.write("### Crime counts by hour of day")
                hourly = trends_df.groupby('hour_of_day')['crime_count'].sum().reset_index()
                st.bar_chart(hourly.set_index('hour_of_day'))
            else:
                st.info("No trend data available. Run the Spark batch job.")
        except Exception as e:
            st.warning("No trend data found or table not created yet.")
        conn.close()

elif page == "Hotspots":
    st.header("Crime Hotspots (K-Means)")
    conn = get_pg_connection()
    if conn:
        try:
            hotspots_df = pd.read_sql("SELECT cluster_label, centroid_lat AS lat, centroid_lon AS lon, crime_count FROM hotspots", conn)
            if not hotspots_df.empty:
                st.map(hotspots_df)
                st.dataframe(hotspots_df)
            else:
                st.info("No hotspot data available. Run the Spark batch job.")
        except Exception as e:
            st.warning("No hotspot data found or table not created yet.")
        conn.close()
