import pytest

from src.product import LawnGrass, Product, Smartphone


def test_product(product_first):
    assert product_first.name == "Samsung Galaxy S23 Ultra"
    assert product_first.description == "256GB, Серый цвет, 200MP камера"
    assert product_first.price == 180000.0
    assert product_first.quantity == 5


def test_price_lower_confirmed(monkeypatch, product_first):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product_first.price = 150000.0
    assert product_first.price == 150000.0


def test_price_lower_cancelled(monkeypatch, product_first, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product_first.price = 150000.0
    assert product_first.price == 180000.0  # цена не изменилась
    assert "Действие отменено" in capsys.readouterr().out


def test_price_any_other_answer_cancels(monkeypatch, product_first):
    monkeypatch.setattr("builtins.input", lambda _: "наверное")
    product_first.price = 150000.0
    assert product_first.price == 180000.0


def test_new_product_from_dict():
    data = {
        "name": "Xiaomi Redmi Note 11",
        "description": "1024GB, Синий",
        "price": 31000.0,
        "quantity": 14,
    }
    product = Product.new_product(data)
    assert isinstance(product, Product)
    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14


def test_new_product_merges_duplicate(product_first):
    data = {"name": product_first.name, "description": "x", "price": 190000.0, "quantity": 3}

    result = Product.new_product(data, products=[product_first])

    assert result is product_first
    assert product_first.quantity == 8  # 5 + 3
    assert product_first.price == 190000.0  # из двух цен выбрана более высокая


def test_price_setter_rejects_non_positive(product_first, capsys):
    # пробуем присвоить некорректную цену
    product_first.price = 0

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    # цена осталась прежней
    assert product_first.price == 180000.0


def test_price_setter_rejects_negative(product_first, capsys):
    product_first.price = -100

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product_first.price == 180000.0


def test_add_same_class():
    smartphone1 = Smartphone("iPhone 15", "512GB", 210000.0, 8, 500, "15 Pro", 512, "Black")
    smartphone2 = Smartphone("Galaxy S23", "256GB", 180000.0, 5, 480, "S23 Ultra", 256, "Grey")

    assert smartphone1 + smartphone2 == 210000.0 * 8 + 180000.0 * 5


def test_add_different_classes_raises():
    smartphone1 = Smartphone("iPhone 15", "512GB", 210000.0, 8, 500, "15 Pro", 512, "Black")
    grass1 = LawnGrass("Газонная трава", "Элитная", 500.0, 20, "Россия", 7, "Зелёный")

    with pytest.raises(TypeError, match="одного класса"):
        smartphone1 + grass1

    with pytest.raises(TypeError, match="одного класса"):
        smartphone1 + Product("Обычный товар", "Не смартфон", 1000.0, 3)


def test_inheritance():
    assert issubclass(Smartphone, Product)
    assert issubclass(LawnGrass, Product)

    phone = Smartphone("iPhone 15", "512GB", 210000.0, 8, 500, "15 Pro", 512, "Black")
    assert isinstance(phone, Product)

    grass = LawnGrass("Газонная трава", "Элитная", 500.0, 20, "Россия", 7, "Зелёный")
    assert isinstance(grass, Product)


def test_product_str(product_first):
    assert str(product_first) == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    )


def test_new_product_keeps_lower_price(product_first):
    data = {"name": product_first.name, "description": "x", "price": 100000.0, "quantity": 2}

    result = Product.new_product(data, products=[product_first])

    assert result is product_first
    assert product_first.quantity == 7  # 5 + 2
    assert product_first.price == 180000.0  # более низкая цена не применилась


def test_product_rejects_zero_quantity():
    with pytest.raises(ValueError, match="Товар с нулевым количеством не может быть добавлен"):
        Product("Пустой", "Нет в наличии", 100.0, 0)
