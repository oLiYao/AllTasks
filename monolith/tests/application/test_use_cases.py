import pytest

from monolith.app.application.use_cases import (
    CreateProduct,
    CreateProductInput,
    ListProducts,
)
from monolith.app.domain.models import Product, ValidationError


class InMemoryRepo:
    def __init__(self):
        self.items = []
        self._next_id = 1

    async def create(self, name: str, price: float) -> Product:
        p = Product(id=self._next_id, name=name, price=price)
        self._next_id += 1
        self.items.append(p)
        return p

    async def list(self):
        return list(self.items)


@pytest.mark.asyncio
async def test_create_product_success():
    repo = InMemoryRepo()
    uc = CreateProduct(repo)
    result = await uc.execute(CreateProductInput(name="Desk", price=10.0))
    assert result.id == 1
    assert result.name == "Desk"


@pytest.mark.asyncio
async def test_create_product_invalid_raises():
    repo = InMemoryRepo()
    uc = CreateProduct(repo)
    with pytest.raises(ValidationError):
        await uc.execute(CreateProductInput(name="", price=10.0))


@pytest.mark.asyncio
async def test_list_products():
    repo = InMemoryRepo()
    create_uc = CreateProduct(repo)
    list_uc = ListProducts(repo)
    await create_uc.execute(CreateProductInput(name="Desk", price=10.0))
    products = await list_uc.execute()
    assert len(products) == 1
    assert products[0].name == "Desk"

