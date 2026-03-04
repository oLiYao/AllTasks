from dataclasses import dataclass
from typing import List, Protocol

from monolith.app.domain.models import Product, ValidationError


class ProductRepository(Protocol):
    async def create(self, name: str, price: float) -> Product: ...

    async def list(self) -> List[Product]: ...


@dataclass
class CreateProductInput:
    name: str
    price: float


class CreateProduct:
    def __init__(self, repo: ProductRepository) -> None:
        self._repo = repo

    async def execute(self, data: CreateProductInput) -> Product:
        # Domain validation via entity
        _ = Product(id=None, name=data.name, price=data.price)
        return await self._repo.create(name=data.name, price=data.price)


class ListProducts:
    def __init__(self, repo: ProductRepository) -> None:
        self._repo = repo

    async def execute(self) -> List[Product]:
        return await self._repo.list()

