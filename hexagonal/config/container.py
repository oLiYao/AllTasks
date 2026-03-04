import os
from functools import lru_cache

from hexagonal.adapters.db.repository import PostgresOrderRepository, init_db
from hexagonal.adapters.file.repository import CsvOrderRepository
from hexagonal.core.ports import OrderRepository


@lru_cache
def get_repo_adapter_name() -> str:
    return os.getenv("REPO_ADAPTER", "db").lower()


async def init_infrastructure() -> None:
    if get_repo_adapter_name() == "db":
        await init_db()


def get_order_repository() -> OrderRepository:
    adapter = get_repo_adapter_name()
    if adapter == "file":
        return CsvOrderRepository()
    return PostgresOrderRepository()

