"""Тесты точки входа src/main.py."""

import runpy
from pathlib import Path

from src.category import Category

MAIN_PATH = Path(__file__).resolve().parent.parent / "src" / "main.py"


def run_main(monkeypatch, sample_data, answer="y"):
    """Запускает main.py как скрипт с подменой чтения JSON и input."""
    monkeypatch.setattr("src.utils.read_json", lambda path: sample_data)
    monkeypatch.setattr("builtins.input", lambda _: answer)
    runpy.run_path(str(MAIN_PATH), run_name="__main__")


def test_main_prints_categories_and_products(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data)
    out = capsys.readouterr().out

    assert "Смартфоны" in out
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n" in out
    # товар добавлен через add_product и попал в вывод
    assert '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n' in out


def test_main_final_counters(monkeypatch, sample_data):
    run_main(monkeypatch, sample_data)

    json_products = sum(len(c["products"]) for c in sample_data)  # 4
    # 4 из JSON + 3 в category1 при создании + 1 через add_product
    assert Category.product_count == json_products + 4
    assert Category.category_count == 3


def test_main_price_lowering_confirmed(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data, answer="y")
    out = capsys.readouterr().out

    assert "800\n" in out


def test_main_price_lowering_cancelled(monkeypatch, sample_data, capsys):
    run_main(monkeypatch, sample_data, answer="n")
    out = capsys.readouterr().out

    assert "Действие отменено" in out
    # цена не изменилась: строка "800\n" не должна появиться
    assert "800\n" not in out
