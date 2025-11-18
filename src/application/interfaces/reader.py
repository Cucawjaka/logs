from collections.abc import Generator
from datetime import date
from typing import Protocol

from domain.log import Log

CHUNK_SIZE = 1024 * 64


class IReader(Protocol):
    """Интерфейс классов, читающих файл."""

    def read(
        self, from_date: date | None = None, to_date: date | None = None
    ) -> Generator[Log, None, None]:
        """Читает файл(ы) и возвращает генератор логов.

        Args:
            from_date (date | None, optional): начальная дата. Defaults to None.
            to_date (date | None, optional): конечная дата. Defaults to None.

        Raises:
            UnsupportedExtensionError: формат файла не поддерживается
            FileDoesNotExistError: файл для анализа не существует

        Yields:
            Generator[Log, None, None]: экземпляры класса Log

        """
        ...

    @property
    def path(self) -> str:
        """Возвращает список файлов с которых проводилось чтение.

        Returns:
            str: список прочитанных файлов

        """
        ...
