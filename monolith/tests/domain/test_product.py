import pytest

from monolith.app.domain.models import Product, ValidationError


def test_product_valid():
    p = Product(id=None, name="Desk", price=100.0)
    assert p.name == "Desk"
    assert p.price == 100.0


@pytest.mark.parametrize(
    "name,price",
    [
        ("", 10.0),
        ("   ", 10.0),
    ],
)
def test_product_empty_name(name, price):
    with pytest.raises(ValidationError):
        Product(id=None, name=name, price=price)


def test_product_negative_price():
    with pytest.raises(ValidationError):
        Product(id=None, name="Desk", price=-1.0)

