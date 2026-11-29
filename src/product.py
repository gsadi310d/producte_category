from __future__ import annotations


class Product:
    name: str
    description: str
    price: float
    quantity: list

    def __init__(self, name, description, price, quantity=None):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity if quantity else []

    @classmethod
    def new_product(cls, data: dict, products: list | None = None) -> "Product":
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
            quantity=["quantity"],
        )

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        self.__price = new_price