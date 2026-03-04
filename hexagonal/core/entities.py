from dataclasses import dataclass


class ValidationError(ValueError):
    pass


@dataclass(frozen=True)
class Order:
    id: str
    sku: str
    qty: int

    def __post_init__(self) -> None:
        if not self.sku or not self.sku.strip():
            raise ValidationError("sku must not be empty")
        if self.qty is None or self.qty <= 0:
            raise ValidationError("qty must be greater than 0")

