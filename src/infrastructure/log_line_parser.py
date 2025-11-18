import logging
import re
from datetime import datetime

from domain.log import Log

IP_PATTERN = r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
DATETIME_PATTERN = r"\[(.*)\]"
PATTERN = (
    IP_PATTERN
    + r" - (\S+) "
    + DATETIME_PATTERN
    + r" \"(.*?)\" (\d+) (\d+) \"(.*?)\" \"(.*?)\""
)

logger = logging.getLogger(__name__)


class LogLineParser:
    """Класс для парсинга строк из лог-файлов."""

    def __init__(self) -> None:
        self._regex: re.Pattern = re.compile(PATTERN)

    def parse(self, log_line: str) -> Log | None:
        """Парсит строку с логом и возвращает объект Log.

        Args:
            log_line (str): строка из файла с логами

        Returns:
            Log | None: экземпляр класса  Log или None в случае невалидной строки

        """
        if match := self._regex.search(log_line):
            groups: tuple[str, ...] = match.groups()
            try:
                time_local: datetime = datetime.strptime(
                    groups[2], "%d/%b/%Y:%H:%M:%S %z"
                )
            except ValueError:
                logger.warning(f"Невалидная дата: {log_line}")
                return None
            return Log(
                remote_addr=groups[0],
                remote_user=groups[1],
                time_local=time_local,
                request=groups[3],
                status=int(groups[4]),
                body_bytes_sent=int(groups[5]),
                http_referer=groups[6],
                http_user_agent=groups[7],
            )
        logger.warning(f"Невалидный формат строки: {log_line}")
        return None
