from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Orders Service")


class OrderCreateDTO(BaseModel):
    userId: int = Field(gt=0)
    itemId: int = Field(gt=0)
    qty: int = Field(gt=0)


ORDERS = []
NEXT_ID = 1


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/orders", status_code=201)
async def create_order(body: OrderCreateDTO):
    global NEXT_ID
    order_id = NEXT_ID
    NEXT_ID += 1
    order = {"id": order_id, "userId": body.userId, "itemId": body.itemId, "qty": body.qty}
    ORDERS.append(order)
    return {"id": order_id}

