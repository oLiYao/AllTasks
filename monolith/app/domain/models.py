from dataclasses import dataclass
from typing import Optional


class ValidationError(ValueError):
    pass


@dataclass(frozen=True)
class Product:
    id: Optional[int]
    name: str
    price: float

    def __post_init__(self) -> None:
        validate_product(self)


def validate_product(product: Product) -> None:
    name = (product.name or "").strip()
    if not name:
        raise ValidationError("name must not be empty")
    if len(name) > 100:
        raise ValidationError("name length must be <= 100")
    if product.price is None or product.price <= 0:
        raise ValidationError("price must be greater than 0")

