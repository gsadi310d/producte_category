from src.product import Product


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
