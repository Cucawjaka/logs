from abc import ABC
from typing import Generic, TypeVar

from exceptions.application_errors import FactoryError

T = TypeVar("T")


class BaseFactory(ABC, Generic[T]):
    """Базовая фабрика с общей логикой создания объектов."""

    _registry: dict[str, type[T]]
    _error_msg: str = "Unknown type"

    def create(self, key: str, *args: object, **kwargs: object) -> T:
        """Функция создания объекта.

        Args:
            key (str): тип создаваемого объекта
            *args (object): аргументы для конструктора создаваемого объекта
            **kwargs (object): аргументы для конструктора создаваемого объекта

        Raises:
            FactoryError: невалидный тип создаваемого объекта

        Returns:
            T: экземпляр класса

        """
        if cls := self._registry.get(key):
            return cls(*args, **kwargs)
        msg = f"{self._error_msg}: {key}"
        raise FactoryError(msg)
