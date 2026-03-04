import json
import os
from uuid import uuid4

from kafka import KafkaConsumer, KafkaProducer


KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
ORDERS_TOPIC = os.getenv("ORDERS_TOPIC", "orders.events")

consumer = KafkaConsumer(
    ORDERS_TOPIC,
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    group_id="billing",
    enable_auto_commit=True,
)

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


PROCESSED = set()


def main() -> None:
    for msg in consumer:
        event = msg.value
        if event.get("type") != "OrderCreated":
            continue
        order_id = event["orderId"]
        if order_id in PROCESSED:
            # idempotent: skip duplicates
            continue
        PROCESSED.add(order_id)
        amount = float(event["qty"]) * 100.0
        payment_event = {
            "type": "PaymentCaptured",
            "orderId": order_id,
            "amount": amount,
            "ts": event.get("ts"),
        }
        producer.send(ORDERS_TOPIC, payment_event)
        producer.flush()


if __name__ == "__main__":
    main()

