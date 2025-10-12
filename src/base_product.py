from abc import ABC
from abc import abstractmethod


class BaseProduct(ABC):
    @classmethod
    @abstractmethod
    def new_product(cls, *args: object, **kwargs: object) -> "BaseProduct":
        """Абстрактный метод для создания нового продукта из словаря с данными"""
        pass

    @abstractmethod
    def __add__(self, other: "BaseProduct") -> float:
        """Абстрактный метод для сложения продуктов"""
        pass
