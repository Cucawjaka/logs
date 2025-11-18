from application.interfaces.reader import CHUNK_SIZE, IReader
from infrastructure.log_line_parser import LogLineParser
from infrastructure.paths_parser import PathsParser
from infrastructure.readers.local_file_reader import LocalFileReader
from infrastructure.readers.remote_file_reader import RemoteFileReader
from utils.is_url import is_url


class ReaderFactory:
    """Класс-фабрика для создания классов для чтения файлов."""

    def __init__(self) -> None:
        self._error_msg: str = "Unknown reader type"

    def create(
        self,
        log_parser: LogLineParser,
        file_paths: list[str],
        chunk_size: int = CHUNK_SIZE,
    ) -> list[IReader]:
        """Функция создания объекта.

        Args:
            log_parser (LogLineParser): парсер логов
            file_paths (list[str]): файлы для чтения
            path_parser (PathSolver): парсер glob путей
            chunk_size (int): размер чанка при чтении файла

        Returns:
            list[IReader]: объекты классов, реализубщих интерфейс IReader

        """
        parsed_paths: list[str] = PathsParser.parse_and_validate_paths(file_paths)

        return [
            (
                RemoteFileReader(file_path, chunk_size, log_parser)
                if is_url(file_path)
                else LocalFileReader(file_path, chunk_size, log_parser)
            )
            for file_path in parsed_paths
        ]
