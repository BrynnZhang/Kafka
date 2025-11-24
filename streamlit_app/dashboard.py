import streamlit as st
import pandas as pd
import psycopg2
import time

st.set_page_config(page_title="IoT Sensors Live", layout="wide")

def load_data():
    conn = psycopg2.connect(
        dbname="sensors",
        user="vscode",
        password="vscode",
        host="localhost",
        port=5432
    )
    df = pd.read_sql("SELECT * FROM sensor_data ORDER BY ts DESC LIMIT 200", conn)
    conn.close()
    return df

placeholder = st.empty()

while True:
    df = load_data()

    with placeholder.container():
        st.title("🌡️ Real-Time IoT Sensor Dashboard")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📈 Temperature Over Time")
            st.line_chart(df[["ts", "temperature"]].set_index("ts"))

        with col2:
            st.subheader("💧 Humidity Over Time")
            st.line_chart(df[["ts", "humidity"]].set_index("ts"))

        st.subheader("📋 Latest 20 data points")
        st.dataframe(df.head(20))

    time.sleep(2)


st.subheader("🚨 Anomalies Detected")
anomalies = df[df["anomaly"] == True]
st.dataframe(anomalies.tail(10))
