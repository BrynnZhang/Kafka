# Kafka


## Structure
```
Kafka/
│── producer/               # Kafka producers generating synthetic IoT sensor data
│    └── sensor_producer.py
│
│── consumer/
│    └── pg_consumer.py     # Kafka consumer → write to PostgreSQL
│
│── streamlit_app/
│    └── dashboard.py       # Live real-time dashboard
│
│── docker-compose.yml      # Kafka, Zookeeper, PostgreSQL containers
│── requirements.txt
│── README.md
```