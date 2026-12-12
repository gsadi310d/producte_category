"""Тесты точки входа src/main.py."""

import runpy
from pathlib import Path

from src.category import Category

MAIN_PATH = Path(__file__).resolve().parent.parent / "src" / "main.py"


def run_main(monkeypatch, sample_data):
    """Запускает main.py как скрипт с подменой чтения JSON."""
    monkeypatch.setattr("src.utils.read_json", lambda path: sample_data)
    runpy.run_path(str(MAIN_PATH), run_name="__main__")


def test_main_prints_json_products(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    # товары из JSON выведены в строковом виде категории
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n" in out
    assert "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n" in out
    assert "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n" in out


def test_main_str_product(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Работа __str__ product" in out


def test_main_iterator(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Работа итератора" in out
    # каждый товар category1 выведен в цикле (name и цена)
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт." in out
    assert "Iphone 15, 210000.0 руб. Остаток: 8 шт." in out
    assert "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт." in out


def test_main_final_counters(monkeypatch, sample_data):
    run_main(monkeypatch, sample_data)

    # 4 товара из JSON + 3 вручную для category1
    assert Category.product_count == 7
    # 2 категории из JSON + category1
    assert Category.category_count == 3
