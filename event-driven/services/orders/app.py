from fastapi import FastAPI
from pydantic import BaseModel, Field
from kafka import KafkaProducer
import json
import os
from datetime import datetime, timezone
from uuid import uuid4


KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
ORDERS_TOPIC = os.getenv("ORDERS_TOPIC", "orders.events")

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

app = FastAPI(title="Orders Event Service")


class OrderCreateDTO(BaseModel):
    userId: int = Field(gt=0)
    itemId: int = Field(gt=0)
    qty: int = Field(gt=0)


@app.post("/orders", status_code=201)
async def create_order(body: OrderCreateDTO):
    order_id = str(uuid4())
    event = {
        "type": "OrderCreated",
        "orderId": order_id,
        "userId": body.userId,
        "itemId": body.itemId,
        "qty": body.qty,
        "ts": datetime.now(timezone.utc).isoformat(),
    }
    producer.send(ORDERS_TOPIC, event)
    producer.flush()
    return {"orderId": order_id}

