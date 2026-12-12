# Архитектура

## Схема

```
src/
├── main.py             # точка входа: сборка данных и вывод отчёта
├── product.py          # Product, Smartphone, LawnGrass
├── category.py         # Category: счётчики, итерация, add_product
├── product_iterator.py # класс-итератор по товарам категории
└── utils.py            # чтение JSON, создание объектов из данных

tests/              pytest: conftest + тесты по модулям src
```

## Таблица модулей

| Модуль           | Ответственность                                  | Зависимости                |
|------------------|--------------------------------------------------|----------------------------|
| main             | точка входа: читает данные, печатает категории   | utils                      |
| utils            | чтение JSON, сборка Product и Category из данных | product, category          |
| product          | класс Product: атрибуты товара                   | —                          |
| product_iterator | итератор по товарам категории                    | —                          |
| category         | класс Category: категория и счётчики (классовые) | product, product_iterator  |

## Принципы

- Код в src/, тесты в tests/.
- Каждый модуль проверяется своим тестом: tests/test_<модуль>.py.
- Зависимости идут в одну сторону: main → utils → product/category, category → product.
  Модули не зависят друг от друга циклически: product ничего не знает о category.
- Целостность данных защищается на границах: `add_product` принимает только `Product`
  и наследников (`isinstance`), `__add__` складывает только товары одного класса (`type`).
