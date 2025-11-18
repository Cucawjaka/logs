import logging
from collections.abc import Generator
from datetime import date

import requests

from domain.log import Log
from infrastructure.log_line_parser import LogLineParser

logger = logging.getLogger(__name__)


class RemoteFileReader:
    """Класс для чтения удаленных файлов с логами."""

    def __init__(
        self,
        str_path: str,
        chunk_size: int,
        parser: LogLineParser,
    ) -> None:
        self._chunk_size = chunk_size
        self._str_path: str = str_path
        self._parser: LogLineParser = parser

    def read(
        self, from_date: date | None = None, to_date: date | None = None
    ) -> Generator[Log, None, None]:
        """Читает файл(ы) и возвращает генератор логов.

        Args:
            from_date (date | None, optional): начальная дата. Defaults to None.
            to_date (date | None, optional): конечная дата. Defaults to None.

        Yields:
            Generator[Log, None, None]: экземпляры класса Log

        """
        with requests.get(self._str_path, stream=True, timeout=10) as response:
            logger.info(f"Чтение файла {self._str_path}")
            for log_line in response.iter_lines(
                chunk_size=self._chunk_size, decode_unicode=True
            ):
                log: Log | None = self._parser.parse(log_line)
                if (
                    log
                    and (from_date is None or from_date <= log.time_local.date())
                    and (to_date is None or log.time_local.date() <= to_date)
                ):
                    yield log

    @property
    def path(self) -> str:
        """Возвращает файл с которого проводилось чтение.

        Returns:
            str: прочитанный файл

        """
        return self._str_path
