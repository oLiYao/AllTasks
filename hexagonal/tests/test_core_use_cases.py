import pytest

from hexagonal.core.entities import Order, ValidationError
from hexagonal.core.use_cases import CreateOrder, CreateOrderInput, GetOrder
from hexagonal.core.ports import OrderRepository


class InMemoryRepo(OrderRepository):
    def __init__(self) -> None:
        self.items = {}

    async def create(self, order: Order) -> str:
        self.items[order.id] = order
        return order.id

    async def get_by_id(self, order_id: str):
        return self.items.get(order_id)


def test_order_validation():
    with pytest.raises(ValidationError):
        Order(id="1", sku="", qty=1)
    with pytest.raises(ValidationError):
        Order(id="1", sku="ABC", qty=0)


@pytest.mark.asyncio
async def test_create_order_success():
    repo = InMemoryRepo()
    uc = CreateOrder(repo)
    order_id = await uc.execute(CreateOrderInput(sku="ABC", qty=2))
    assert order_id in repo.items


@pytest.mark.asyncio
async def test_get_order_found():
    repo = InMemoryRepo()
    create_uc = CreateOrder(repo)
    get_uc = GetOrder(repo)
    order_id = await create_uc.execute(CreateOrderInput(sku="ABC", qty=2))
    order = await get_uc.execute(order_id)
    assert order is not None
    assert order.sku == "ABC"


@pytest.mark.asyncio
async def test_get_order_not_found():
    repo = InMemoryRepo()
    get_uc = GetOrder(repo)
    order = await get_uc.execute("nonexistent")
    assert order is None

