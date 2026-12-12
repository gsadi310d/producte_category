"""Тесты точки входа src/main.py."""

import runpy
from pathlib import Path

from src.category import Category

MAIN_PATH = Path(__file__).resolve().parent.parent / "src" / "main.py"


def run_main(monkeypatch, sample_data):
    """Запускает main.py как скрипт с подменённым чтением JSON."""
    monkeypatch.setattr("src.utils.read_json", lambda _: sample_data)
    runpy.run_path("src/main.py", run_name="__main__")


def test_main_prints_json(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Работа c json" in out
    assert "Смартфоны" in out
    assert "Телевизоры" in out


def test_main_prints_category_products(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт." in out
    assert '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.' in out


def test_main_prints_inherited_attributes(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # атрибуты Smartphone
    assert "95.5" in out
    assert "S23 Ultra" in out
    assert "Серый" in out
    # атрибуты LawnGrass
    assert "Россия" in out
    assert "7 дней" in out
    assert "Темно-зеленый" in out


def test_main_add_same_class(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # 180000 * 5 + 210000 * 8
    assert "2580000.0" in out
    # 500 * 20 + 450 * 15
    assert "16750.0" in out


def test_main_add_different_classes_raises(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Возникла ошибка TypeError при попытке сложения" in out


def test_main_add_product_and_counters(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # smartphone3 добавлен в категорию — печатается в списке товаров
    assert "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт." in out

    # 4 товара из JSON + 3 смартфона + 2 травы вручную
    assert Category.product_count == 9
    # 2 категории из JSON + 2 вручную
    assert Category.category_count == 4


def test_main_add_non_product_raises(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Возникла ошибка TypeError при добавлении не продукта" in out
