import json
import psycopg2
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "sensor_topic",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

conn = psycopg2.connect(
    dbname="sensors",
    user="vscode",
    password="vscode",
    host="localhost",
    port=5432
)
cur = conn.cursor()

print("Listening for events...")

for message in consumer:
    data = message.value
    cur.execute(
        """
        INSERT INTO sensor_data (sensor_id, temperature, humidity)
        VALUES (%s, %s, %s)
        """,
        (data["sensor_id"], data["temperature"], data["humidity"])
    )
    conn.commit()
    print("Inserted:", data)
