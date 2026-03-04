import csv
import os
from pathlib import Path
from typing import Optional

from hexagonal.core.entities import Order
from hexagonal.core.ports import OrderRepository


CSV_PATH = Path(os.getenv("CSV_PATH", "/data/orders.csv"))
CSV_PATH.parent.mkdir(parents=True, exist_ok=True)


class CsvOrderRepository(OrderRepository):
    async def create(self, order: Order) -> str:
        file_exists = CSV_PATH.exists()
        with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["id", "sku", "qty"])
            writer.writerow([order.id, order.sku, order.qty])
        return order.id

    async def get_by_id(self, order_id: str) -> Optional[Order]:
        if not CSV_PATH.exists():
            return None
        with CSV_PATH.open("r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["id"] == order_id:
                    return Order(
                        id=row["id"],
                        sku=row["sku"],
                        qty=int(row["qty"]),
                    )
        return None

