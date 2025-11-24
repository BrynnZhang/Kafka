import json
import psycopg2
import numpy as np
from kafka import KafkaConsumer
from sklearn.ensemble import IsolationForest

# --- Kafka consumer ---
consumer = KafkaConsumer(
    "sensor_topic",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="latest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

# --- PostgreSQL connection ---
conn = psycopg2.connect(
    dbname="sensors",
    user="vscode",
    password="vscode",
    host="localhost",
    port=5432
)
cur = conn.cursor()

# --- Isolation Forest model ---
model = IsolationForest(n_estimators=50, contamination=0.05)
buffer = []  # temporary window for training

print("Listening for events with anomaly detection...")

for message in consumer:
    data = message.value

    # prepare X vector for ML: [temperature, humidity]
    x = np.array([[data["temperature"], data["humidity"]]])
    buffer.append(x[0])

    # online training every 50 samples
    if len(buffer) >= 50:
        X_train = np.array(buffer[-50:])  # sliding window
        model.fit(X_train)

    # predict anomaly score (smaller = more abnormal)
    score = model.predict(x)[0]  # 1 = normal, -1 = anomaly

    data_is_anomaly = (score == -1)

    print(f"Data: {data} | Anomaly: {data_is_anomaly}")

    # insert into database
    cur.execute(
        """
        INSERT INTO sensor_data (sensor_id, temperature, humidity, ts)
        VALUES (%s, %s, %s, NOW());
        """,
        (data["sensor_id"], data["temperature"], data["humidity"])
    )
    conn.commit()
