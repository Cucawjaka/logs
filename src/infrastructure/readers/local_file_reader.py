import logging
from collections.abc import Generator
from datetime import date
from pathlib import Path

from domain.log import Log
from infrastructure.log_line_parser import LogLineParser

logger = logging.getLogger(__name__)


class LocalFileReader:
    """Класс для чтения локальных файлов с логами."""

    def __init__(
        self,
        str_path: str,
        chunk_size: int,
        parser: LogLineParser,
    ) -> None:
        self._chunk_size = chunk_size
        self._path: Path = Path(str_path)
        self._paths: list[Path] = []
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
        logger.info(f"Чтение файла {self._path.name}")
        for log_line in self._read_file(self._path):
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
        return self._path.name

    def _read_file(self, path: Path) -> Generator[str, None, None]:
        with path.open(encoding="utf-8") as file:
            context: str = ""

            while chunk := file.read(self._chunk_size):
                lines: list[str] = (context + chunk).splitlines()
                context = lines.pop() if lines else ""
                yield from lines

            if context:
                yield context
