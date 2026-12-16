""" src/category """
from src.base_class import BaseEntity
from src.product import Product
from src.product_iterator import ProductIterator
from src.exceptions import ZeroQuantityProduct


class Category(BaseEntity):
    product_count = 0
    category_count = 0

    def __init__(self, name, description, products=None):
        self.name = name
        self.description = description
        self.__products = products if products else []
        Category.product_count += len(products) if products else 0
        Category.category_count += 1

    def __str__(self) -> str:
        return f"{self.name}, количество продуктов: {self.total_quantity()} шт."

    def __iter__(self):
        return ProductIterator(self)

    def total_quantity(self) -> int:
        """Суммарное количество товаров в категории."""
        return sum(product.quantity for product in self.__products)

    def add_product(self, product: Product):
        if isinstance(product, Product):
            try:
                if product.quantity == 0:
                    raise ZeroQuantityProduct("Нельзя добавить продукт с нулевым количеством")
            except ZeroQuantityProduct as error:
                print(str(error))
            else:
                self.__products.append(product)
                Category.product_count += 1
                print("Продукт добавлен")
            finally:
                print("Процесс добавления продукта завершон\n")
        else:
            raise TypeError(
                "В категорию можно добавлять только объекты класса Product и его наследников\n"
            )

    @property
    def products(self):
        return "".join(
            str(product) + "\n"
            for product in self.__products
        )

    @property
    def products_list(self):
        return self.__products.copy()

    def middle_price(self):
        try:
            return round(sum([product.price for product in self.__products]) / len(self.__products), 2)
        except ZeroDivisionError:
            return 0
