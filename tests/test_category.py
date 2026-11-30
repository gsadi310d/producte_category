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
