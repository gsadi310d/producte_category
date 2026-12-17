import pytest

from src.category import Category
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


def test_add_product_rejects_non_product(category_first):
    before = Category.product_count

    with pytest.raises(TypeError):
        category_first.add_product("строка вместо товара")

    # объект не добавился и счётчик не сдвинулся
    assert Category.product_count == before


def test_category_str(category_first, category_second):
    assert str(category_first) == "Телевизоры, количество продуктов: 7 шт."
    assert str(category_second) == (
        "Смартфоны, количество продуктов: 41 шт."
    )


def test_products_list_returns_copy(category_first):
    products_list = category_first.products_list
    products_list.append("мусор")

    # внутренний список категории не пострадал
    assert "мусор" not in [p.name for p in category_first.products_list]


def test_iterator_full_pass(category_first):
    products = list(category_first)
    assert products == category_first.products_list


def test_iterator_iter_returns_self(category_second):
    iterator = iter(category_second)
    assert iter(iterator) is iterator


def test_add_product_zero_quantity(capsys, category_first, product_first):
    product_first.quantity = 0  # товар жив, количество обнулено после создания
    category_first.add_product(product_first)
    out = capsys.readouterr().out
    assert "нулевым количеством" in out
    assert "Обработка добавления товара завершена" in out
    assert product_first not in category_first.products_list


def test_add_product_success(capsys, category_first, product_first):
    category_first.add_product(product_first)
    out = capsys.readouterr().out
    assert "Продукт добавлен" in out
    assert "Обработка добавления товара завершена" in out
