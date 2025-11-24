import json
import random
import time
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

SENSORS = ["sensor-A", "sensor-B", "sensor-C"]

while True:
    data = {
        "sensor_id": random.choice(SENSORS),
        "temperature": round(random.uniform(18, 32), 2),
        "humidity": round(random.uniform(30, 80), 2),
    }
    print("Sending:", data)
    producer.send("sensor_topic", data)
    time.sleep(1)
