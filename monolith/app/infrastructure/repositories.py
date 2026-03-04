from typing import List

from sqlalchemy import select

from monolith.app.application.use_cases import ProductRepository
from monolith.app.domain.models import Product
from monolith.app.infrastructure.db import ProductRow, get_session


class SqlAlchemyProductRepository(ProductRepository):
    async def create(self, name: str, price: float) -> Product:
        async with get_session() as session:
            row = ProductRow(name=name, price=price)
            session.add(row)
            await session.commit()
            await session.refresh(row)
            return Product(id=row.id, name=row.name, price=float(row.price))

    async def list(self) -> List[Product]:
        async with get_session() as session:
            result = await session.execute(select(ProductRow))
            rows = result.scalars().all()
            return [
                Product(id=row.id, name=row.name, price=float(row.price))
                for row in rows
            ]

