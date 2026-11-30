from src.product_iterator import ProductIterator


class Category:
    product_count = 0
    category_count = 0

    def __init__(self, name, description, products=None):
        self.name = name
        self.description = description
        self.__products = products if products else []
        Category.product_count += len(products) if products else 0
        Category.category_count += 1

    def __str__(self):
        if len(self.__products) == 1:
            return f"{self.name} ({len(self.__products)} продукт.)"
        elif 2 <= len(self.__products) <= 4:
            return f"{self.name} ({len(self.__products)} продукта.)"
        else:
            return f"{self.name} ({len(self.__products)} продуктов.)"

    def __iter__(self):
        return ProductIterator(self)

    def add_product(self, product):
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self):
        return "".join(
            str(product) + "\n"
            for product in self.__products
        )

    @property
    def products_list(self):
        return self.__products.copy()
