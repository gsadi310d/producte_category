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


def test_main_prints_all_categories(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # товары обеих категорий из JSON
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт." in out
    assert '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.' in out


def test_main_order(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # __str__ заказа из базового класса и итоговая стоимость
    assert "Samsung Galaxy S23 Ultra: 2 шт." in out
    assert "360000.0" in out
    # isinstance(order, BaseEntity) печатает True
    assert "True" in out


def test_main_prints_product_attributes(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Iphone 15" in out
    assert "512GB, Gray space" in out
    assert "210000.0" in out
    assert "Xiaomi Redmi Note 11" in out


def test_main_category_info(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # название категории совпало — печатается True
    assert "True" in out
    assert category_line(out) is not None


def category_line(out: str):
    for line in out.splitlines():
        if line.startswith("Смартфоны") and "руб." not in line:
            return line
    return None


def test_main_final_counters(monkeypatch, sample_data):
    run_main(monkeypatch, sample_data)

    # 4 товара из JSON + 4 товара вручную (product1..product4)
    assert Category.product_count == 8
    # 2 категории из JSON + 2 вручную
    assert Category.category_count == 4
