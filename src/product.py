""" src/producte """
from __future__ import annotations

from src.base_class import BaseProduct
from src.print_mixin import PrintMixin


class Product(BaseProduct, PrintMixin):
    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int = 0,
    ) -> None:

        self.name = name
        self.description = description
        self.__price = price
        if quantity > 0:
            self.quantity = quantity if quantity is not None else 0
        else:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        super().__init__()

    def __str__(self):
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        if type(other) is not type(self):
            raise TypeError("Складывать можно только товары одного класса")
        return self.quantity * self.__price + other.quantity * other.__price

    @classmethod
    def new_product(cls, data: dict, products: "list[Product] | None" = None) -> "Product":
        if products:
            for product in products:
                if product.name == data["name"]:
                    product.quantity += data["quantity"]
                    if data["price"] > product.price:
                        product.price = data["price"]
                    return product

        return cls(
            name=data["name"],
            description=data["description"],
            price=data["price"],
            quantity=data["quantity"],
        )

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self.__price:
            answer = input(
                f"Вы понижаете цену с {self.__price} до {new_price}. "
                "Подтвердить изменение? (y/n): "
            ).strip().lower()
            if answer != "y":
                print("Действие отменено, цена не изменена")
                return
        self.__price = new_price


class Smartphone(Product):

    def __init__(self, name, description, price, quantity, efficiency, model, memory, color,):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):

    def __init__(self, name, description, price, quantity, country, germination_period, color,):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
