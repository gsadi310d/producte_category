"""Точка входа проекта."""
from src.category import Category
from src.product import Product
from src.product_iterator import ProductIterator
from src.utils import create_objects_from_json, read_json

if __name__ == "__main__":

    print("Работа c json")
    list_json = read_json("data/products.json")
    print(list_json)
    list_category = create_objects_from_json(list_json)
    print()
    print(list_category[0].name)
    print(list_category[0].products)

    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    print("\nРабота __str__ product")
    print(str(product1))
    print(str(product2))
    print(str(product3))

    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3]
    )


    print("\nРабота итератора")
    iterator = ProductIterator(category1)

    for product in iterator:
        print(product)

    print("\nРабота __str__ category")
    print(str(category1))
    print(str(list_category[0]))
    print(str(list_category[1]))

    print("\nРабота category1.products")
    print(category1.products)

    print("\nРабота __add__ product")
    print(product1 + product2)
    print(product1 + product3)
    print(product2 + product3)
