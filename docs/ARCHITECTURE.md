# Архитектура

## Схема

```
src/
├── main.py             # точка входа: сборка данных и вывод отчёта
├── base_class.py       # BaseProduct и BaseEntity: абстрактные контракты
├── print_mixin.py      # PrintMixin: печать объекта при создании
├── product.py          # Product, Smartphone, LawnGrass
├── category.py         # Category: счётчики, итерация, add_product
├── product_iterator.py # класс-итератор по товарам категории
├── order.py            # Order: заказ одного товара, итоговая стоимость
└── utils.py            # чтение JSON, создание объектов из данных

tests/              pytest: conftest + тесты по модулям src
```

## Таблица модулей

| Модуль           | Ответственность                                             | Зависимости                      |
|------------------|-------------------------------------------------------------|----------------------------------|
| main             | точка входа: читает данные, печатает категории              | utils, product, category, order  |
| utils            | чтение JSON, сборка Product и Category из данных            | product, category                |
| base_class       | абстрактные классы: контракт new_product, total_quantity    | —                                |
| print_mixin      | печать класса и параметров объекта при создании             | —                                |
| product          | класс Product: атрибуты товара                              | base_class, print_mixin          |
| product_iterator | итератор по товарам категории                               | —                                |
| category         | класс Category: категория и счётчики (классовые)            | product, product_iterator        |
| order            | заказ одного товара: проверки, total_price, total_quantity  | base_class, product              |

## Принципы

- Код в src/, тесты в tests/.
- Каждый модуль проверяется своим тестом: tests/test_<модуль>.py.
- Зависимости идут в одну сторону: main → utils → product/category, category → product.
  Модули не зависят друг от друга циклически: product ничего не знает о category.
- Общая функциональность вынесена в абстрактные классы: BaseProduct задаёт контракт создания товара (new_product), BaseEntity — общее строковое представление через абстрактный total_quantity.
+4e
- Целостность данных защищается на границах: add_product принимает только Product и наследников (isinstance), __add__ складывает только товары одного класса (type), заказ проверяет тип товара и положительное количество.
