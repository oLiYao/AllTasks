from dataclasses import asdict
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Path, status
from pydantic import BaseModel, Field

from hexagonal.config.container import get_order_repository, init_infrastructure
from hexagonal.core.entities import Order
from hexagonal.core.use_cases import CreateOrder, CreateOrderInput, GetOrder

app = FastAPI(title="Hexagonal Orders API")


class OrderCreateDTO(BaseModel):
    sku: str = Field(min_length=1)
    qty: int = Field(gt=0)


class OrderDTO(BaseModel):
    id: str
    sku: str
    qty: int


async def get_create_uc() -> CreateOrder:
    repo = get_order_repository()
    return CreateOrder(repo)


async def get_get_uc() -> GetOrder:
    repo = get_order_repository()
    return GetOrder(repo)


@app.on_event("startup")
async def on_startup() -> None:
    await init_infrastructure()


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post(
    "/orders",
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    body: OrderCreateDTO,
    uc: CreateOrder = Depends(get_create_uc),
) -> dict:
    order_id = await uc.execute(CreateOrderInput(sku=body.sku, qty=body.qty))
    return {"id": order_id}


@app.get("/orders/{order_id}", response_model=OrderDTO)
async def get_order(
    order_id: str = Path(..., description="Order ID"),
    uc: GetOrder = Depends(get_get_uc),
) -> OrderDTO:
    order: Optional[Order] = await uc.execute(order_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    return OrderDTO(**asdict(order))

