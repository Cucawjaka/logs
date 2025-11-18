import os
from pathlib import Path

from exceptions.infrastructure_errors import DirectoryPermissionError


class FileWriter:
    """Класс для записи в файл."""

    def write(self, str_path: str, written: str) -> None:
        """Записывает в файл строку.

        Args:
            str_path (str): путь к файлу
            written (str): текст для записи

        Raises:
            DirectoryPermissionError: ошибка прав доступа

        """
        path: Path = Path(str_path)

        if not os.access(path.parent, os.W_OK):
            raise DirectoryPermissionError
        path.write_text(written)
