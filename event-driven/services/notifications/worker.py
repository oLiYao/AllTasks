import json
import os
from kafka import KafkaConsumer, KafkaProducer


KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
ORDERS_TOPIC = os.getenv("ORDERS_TOPIC", "orders.events")

consumer = KafkaConsumer(
    ORDERS_TOPIC,
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    group_id="notifications",
    enable_auto_commit=True,
)

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


def main() -> None:
    for msg in consumer:
        event = msg.value
        if event.get("type") != "PaymentCaptured":
            continue
        order_id = event["orderId"]
        email_event = {
            "type": "EmailSent",
            "orderId": order_id,
            "to": f"user{order_id}@example.com",
            "ts": event.get("ts"),
        }
        print(f"Sending email for order {order_id}")
        producer.send(ORDERS_TOPIC, email_event)
        producer.flush()


if __name__ == "__main__":
    main()

