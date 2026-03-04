import os
from typing import Optional

from sqlalchemy import Integer, String
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from hexagonal.core.entities import Order
from hexagonal.core.ports import OrderRepository


DB_USER = os.getenv("DB_USER", "shop")
DB_PASS = os.getenv("DB_PASS", "shop")
DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "shop")

DATABASE_URL = (
    f"postgresql+asyncpg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


class Base(DeclarativeBase):
    pass


class OrderRow(Base):
    __tablename__ = "orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    sku: Mapped[str] = mapped_column(String(100), nullable=False)
    qty: Mapped[int] = mapped_column(Integer, nullable=False)


engine = create_async_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


class PostgresOrderRepository(OrderRepository):
    async def create(self, order: Order) -> str:
        async with SessionLocal() as session:
            row = OrderRow(id=order.id, sku=order.sku, qty=order.qty)
            session.add(row)
            await session.commit()
            return order.id

    async def get_by_id(self, order_id: str) -> Optional[Order]:
        async with SessionLocal() as session:
            row = await session.get(OrderRow, order_id)
            if row is None:
                return None
            return Order(id=row.id, sku=row.sku, qty=row.qty)

