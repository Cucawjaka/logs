from collections.abc import Callable
from pathlib import Path

import pytest
from pytest_mock import MockerFixture

from application.interfaces.reader import CHUNK_SIZE, IReader
from infrastructure.log_line_parser import LogLineParser
from infrastructure.readers.local_file_reader import LocalFileReader
from infrastructure.readers.remote_file_reader import RemoteFileReader


@pytest.fixture
def local_file_with_invalid_lines(tmp_path: Path) -> Path:
    """Создает файл с невалидными строками до теста и удаляет после."""
    file_path: Path = tmp_path / "log.log"
    file_path.touch()

    lines: list[str] = [
        "93.180.71.3 - - [17/May/2015:08:05:23 +0000] "
        '"GET /downloads/product_1 HTTP/1.1" 304 0 "-" '
        '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"',
        "unvalid line",
        "another unvalid line",
        "93.180.71.3 - - [17/May/2015:08:05:32 +0000] "
        '"GET /downloads/product_1 HTTP/1.1" 304 0 "-" '
        '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"',
    ]

    with file_path.open("a", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")

    return file_path


@pytest.fixture
def mock_log_line_parser(mocker: MockerFixture) -> LogLineParser:
    """Возваращет мок для парсера логов."""
    return mocker.Mock(spec=LogLineParser)


@pytest.fixture
def log_line_parser() -> LogLineParser:
    """Возваращет экземпляр парсера логов."""
    return LogLineParser()


@pytest.fixture
def local_file_reader_factory_with_mock_parser(
    mock_log_line_parser: LogLineParser,
) -> Callable[[str], IReader]:
    """Возвращает экземпляр класса LocalFileReader."""

    def local_file_reader(str_path: str) -> IReader:
        return LocalFileReader(str_path, CHUNK_SIZE, mock_log_line_parser)

    return local_file_reader


@pytest.fixture
def local_file_reader_factory(
    log_line_parser: LogLineParser,
) -> Callable[[str], IReader]:
    """Возвращает экземпляр класса LocalFileReader."""

    def local_file_reader(str_path: str) -> IReader:
        return LocalFileReader(str_path, CHUNK_SIZE, log_line_parser)

    return local_file_reader


@pytest.fixture
def remote_file_reader_factory(
    mock_log_line_parser: LogLineParser,
) -> Callable[[str], IReader]:
    """Возвращает экземпляр класса LocalFileReader."""

    def remote_file_reader(str_path: str) -> IReader:
        return RemoteFileReader(str_path, CHUNK_SIZE, mock_log_line_parser)

    return remote_file_reader
