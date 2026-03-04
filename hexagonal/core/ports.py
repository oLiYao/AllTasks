from typing import Protocol, Optional

from hexagonal.core.entities import Order


class OrderRepository(Protocol):
    async def create(self, order: Order) -> str: ...

    async def get_by_id(self, order_id: str) -> Optional[Order]: ...

