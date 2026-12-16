import pytest

from src.exceptions import ZeroQuantityProduct
from src.order import Order
from src.product import Smartphone


@pytest.fixture
def phone():
    return Smartphone("iPhone 15", "512GB", 210000.0, 8, 500, "15 Pro", 512, "Black")


def test_order_rejects_non_product():
    with pytest.raises(TypeError):
        Order("не продукт", 1)  # type: ignore[arg-type]


def test_order_rejects_non_positive_quantity(phone):
    with pytest.raises(ZeroQuantityProduct):
        Order(phone, 0)


def test_order_total_price(phone):
    order = Order(phone, 2)
    assert order.total_price == 420000.0  # 210000 * 2


def test_order_str(phone):
    assert str(Order(phone, 2)) == "iPhone 15: 2 шт."


def test_order_total_quantity(phone):
    assert Order(phone, 2).total_quantity() == 2
