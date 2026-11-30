from __future__ import annotations


class Product:
    def __init__(self, name, description, price, quantity=None):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity if quantity else []

    def __str__(self):
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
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
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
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
