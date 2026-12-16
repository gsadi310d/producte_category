"""Класс заказа: один товар, количество и итоговая стоимость."""
from src.base_class import BaseEntity
from src.product import Product


class Order(BaseEntity):
    """Заказ содержит ровно один товар и его количество."""

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(product, Product):
            raise TypeError("В заказ можно передать только Product и его наследников")
        if quantity <= 0:
            raise ValueError("Количество товара в заказе должно быть положительным")

        self.product = product
        self.quantity = quantity

    def __str__(self):
        return f"{self.product.name}: {self.total_quantity()} шт.\n"

    def total_quantity(self) -> int:
        """Количество товара в заказе."""
        return self.quantity

    @property
    def total_price(self) -> float:
        """Итоговая стоимость заказа: цена товара умножить на количество."""
        return self.product.price * self.quantity
