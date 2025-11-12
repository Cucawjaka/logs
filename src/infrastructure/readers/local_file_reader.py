from collections.abc import Generator
from datetime import date, datetime, timedelta
from pathlib import Path

from domain.log import Log
from infrastructure.log_line_parser import LogLineParser

MAX_POSSIBLE_ERROR_SEC = 300


class LocalFileReader:
    """Класс для чтения локальных файлов с логами."""

    def __init__(
        self,
        str_path_with_glob: str,
        chunk_size: int,
        parser: LogLineParser,
    ) -> None:
        self._chunk_size = chunk_size
        self._str_path_with_glob: str = str_path_with_glob
        self._paths: list[str] = []
        self._parser: LogLineParser = parser

    def read(
        self, from_date: date | None, to_date: date | None
    ) -> Generator[Log, None, None]:
        """Читает файл(ы) и возвращает генератор логов."""
        path_generator: Generator[Path, None, None] = self._get_paths_list(
            self._str_path_with_glob
        )

        for path in path_generator:
            from_pos, to_pos = self._find_from_and_to_pos_by_date(
                path, from_date, to_date
            )
            for log_line in self._read_file(path, from_pos, to_pos):
                log: Log | None = self._parser.parse(log_line)
                if (
                    log
                    and (from_date and from_date <= log.time_local.date())
                    and (to_date and log.time_local.date() <= to_date)
                ):
                    yield log

    def _find_from_and_to_pos_by_date(
        self,
        path: Path,
        from_date: date | None,
        to_date: date | None,
        max_error_sec: int = MAX_POSSIBLE_ERROR_SEC,
    ) -> tuple[int, int]:
        from_pos, to_pos = path.stat().st_size, 0

        with path.open("r") as file:
            if from_date:
                adjusted_from_date: datetime = datetime.combine(
                    from_date, datetime.min.time()
                ) - timedelta(seconds=max_error_sec)
                left, right = 0, path.stat().st_size

                while left < right:
                    middle: int = left + (right - left) // 2
                    file.seek(middle)
                    file.readline()
                    current_line_pos: int = file.tell()
                    log_line: str = file.readline()

                    if log := self._parser.parse(log_line):
                        if log.time_local >= adjusted_from_date:
                            from_pos = current_line_pos
                            right = current_line_pos - 1
                        else:
                            left = middle + 1
                    else:
                        right -= 1
                        continue

            if to_date:
                adjusted_to_date: datetime = datetime.combine(
                    to_date, datetime.min.time()
                ) + timedelta(seconds=max_error_sec)

                left, right = 0, path.stat().st_size

                while left < right:
                    middle: int = left + (right - left) // 2
                    file.seek(middle)
                    file.readline()
                    current_line_pos: int = file.tell()
                    log_line: str = file.readline()

                    if log := self._parser.parse(log_line):
                        if log.time_local <= adjusted_to_date:
                            to_pos = current_line_pos
                            left = middle + 1
                        else:
                            right = current_line_pos - 1
                    else:
                        left += 1
                        continue

        return from_pos, to_pos

    def get_paths_list(self) -> list[str]:
        """Возвращает список файлов с которых проводилось чтение."""
        return self._paths

    def _read_file(
        self, path: Path, from_pos: int, to_pos: int
    ) -> Generator[str, None, None]:
        with path.open(encoding="utf-8") as file:
            file.seek(from_pos)
            context: str = ""
            rest_bytes: int = to_pos - from_pos

            while rest_bytes > 0:
                chunk_size: int = min(self._chunk_size, rest_bytes)
                chunk: str = file.read(chunk_size)
                if not chunk:
                    break
                rest_bytes -= chunk_size
                lines: list[str] = (context + chunk).splitlines()
                context = lines.pop() if lines else ""
                yield from lines

            if context:
                yield context

    def _get_paths_list(self, str_path: str) -> Generator[Path, None, None]:
        for path in Path().rglob(str_path):
            self._paths.append(str(path))
            yield path
