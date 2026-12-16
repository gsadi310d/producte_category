"""Тесты точки входа src/main.py."""

import runpy
from pathlib import Path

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
