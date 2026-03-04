from dataclasses import dataclass
from typing import Optional
from uuid import uuid4

from hexagonal.core.entities import Order, ValidationError
from hexagonal.core.ports import OrderRepository


@dataclass
class CreateOrderInput:
    sku: str
    qty: int


class CreateOrder:
    def __init__(self, repo: OrderRepository) -> None:
        self._repo = repo

    async def execute(self, data: CreateOrderInput) -> str:
        order_id = str(uuid4())
        # Validation happens in entity
        order = Order(id=order_id, sku=data.sku, qty=data.qty)
        await self._repo.create(order)
        return order_id


class GetOrder:
    def __init__(self, repo: OrderRepository) -> None:
        self._repo = repo

    async def execute(self, order_id: str) -> Optional[Order]:
        if not order_id:
            raise ValidationError("order_id must not be empty")
        return await self._repo.get_by_id(order_id)

