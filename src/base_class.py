"""Абстрактный базовый класс для сущностей каталога."""
from abc import ABC, abstractmethod


class BaseProducte(ABC):

    @classmethod
    @abstractmethod
    def new_product(cls, *args, **kwargs):
        """Создаёт объект товара из словаря данных (реализуют наследники)."""


class BaseEntity(ABC):
    """Общие свойства сущностей: название и общее количество товара."""

    @abstractmethod
    def total_quantity(self) -> int:
        """Общее количество товара в сущности (реализуют наследники)."""
