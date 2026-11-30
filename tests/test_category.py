from src.category import Category
from src.product import Product
from src.product_iterator import ProductIterator


def test_category(category_first, category_second):
    # Телевизоры: один товар
    assert category_first.name == "Телевизоры"
    assert category_first.description == (
        "Современный телевизор, который позволяет наслаждаться просмотром, "
        "станет вашим другом и помощником"
    )
    # products — теперь строка в формате "Название, Х руб. Остаток: Х шт.\n"
    assert category_first.products == "LG, 123000.0 руб. Остаток: 7 шт.\n"

    expected = (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n"
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n"
    )
    assert category_second.products == expected

    # Счётчики — общеклассные, накапливаются от обеих категорий
    assert category_first.product_count == 5
    assert category_first.category_count == 2
    assert category_second.product_count == 5
    assert category_second.category_count == 2


def test_str_category_one_product(category_first):
    assert str(category_first) == "Телевизоры (1 продукт.)"


def test_str_category_two_to_four_products(category_second):
    # в category_second 4 товара — вторая ветка
    assert str(category_second) == "Смартфоны (4 продукта.)"


def test_str_category_five_products():
    products = [
        Product("Товар 1", "Описание", 1000.0, 1),
        Product("Товар 2", "Описание", 1000.0, 1),
        Product("Товар 3", "Описание", 1000.0, 1),
        Product("Товар 4", "Описание", 1000.0, 1),
        Product("Товар 5", "Описание", 1000.0, 1),
    ]
    category = Category("Тест", "Описание", products)
    assert str(category) == "Тест (5 продуктов.)"


def test_add_product(category_first, product_first):
    # перед добавлением Samsung в категории нет
    assert "Samsung Galaxy S23 Ultra" not in category_first.products

    before = Category.product_count

    result = category_first.add_product(product_first)

    assert result is None
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт." in category_first.products
    # метод увеличивает счётчик ровно на 1
    assert Category.product_count == before + 1


def test_category_iter(category_second):
    iterator = iter(category_second)

    assert isinstance(iterator, ProductIterator)

    products = list(category_second)
    assert len(products) == 4
    assert products[0].name == "Samsung Galaxy S23 Ultra"
    assert products[-1].name == "Xiaomi Redmi Note 11"
