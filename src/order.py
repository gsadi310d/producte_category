"""Класс заказа: один товар, количество и итоговая стоимость."""
from src.base_class import BaseEntity
from src.exceptions import ZeroQuantityProduct
from src.product import Product


class Order(BaseEntity):
    """Заказ содержит ровно один товар и его количество."""

    def __init__(self, product: Product, quantity: int):
        if not isinstance(product, Product):
            raise TypeError("В заказ можно добавлять только объекты класса Product и его наследников")
        try:
            if quantity <= 0 or product.quantity == 0:
                raise ZeroQuantityProduct(
                    "Товар с нулевым количеством не может быть добавлен в заказ"
                )
        except ZeroQuantityProduct as error:
            print(str(error))
            raise
        else:
            self.product = product
            self.quantity = quantity
        finally:
            print("Обработка добавления товара в заказ завершена")

    def __str__(self):
        return f"{self.product.name}: {self.total_quantity()} шт."

    def total_quantity(self) -> int:
        """Количество товара в заказе."""
        return self.quantity

    @property
    def total_price(self) -> float:
        """Итоговая стоимость заказа: цена товара умножить на количество."""
        return self.product.price * self.quantity
