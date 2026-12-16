"""Точка входа проекта."""
from src.category import Category
from src.product import Product
from src.utils import create_objects_from_json, read_json

if __name__ == "__main__":

    print("Работа c json")
    list_json = read_json("data/products.json")
    print(list_json)
    list_category = create_objects_from_json(list_json)
    print()
    for category in list_category:
        print(category.name)
        print(category.products)

    try:
        product_invalid = Product("Бракованный товар", "Неверное количество", 1000.0, 0)
    except ValueError:
        print(
            "Возникла ошибка ValueError прерывающая работу программы"
            " при попытке добавить продукт с нулевым количеством")
    else:
        print("Не возникла ошибка ValueError при попытке добавить продукт с нулевым количеством")

    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    category1 = Category("Смартфоны", "Категория смартфонов", [product1, product2, product3])

    print("\nwork_middle_price()")
    print(category1.middle_price())

    print("\nwork_middle_price_zero()")
    category_empty = Category("Пустая категория", "Категория без продуктов", [])
    print(category_empty.middle_price())

    print("\nwork_add_product")
    category1.add_product(Product("POCO M8", "512GB, Желтый", 48000.0, 11))
    print(category1.products_list)

    # print("\nTest_add_product_zero")
    # category1.add_product(Product("POCO M8", "512GB, Зеленый", 48000.0))
    # print(category1.products_list)
