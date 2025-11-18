from pathlib import Path

import pytest

from exceptions.infrastructure_errors import (
    FileDoesNotExistError,
    UnsupportedExtensionError,
)
from infrastructure.paths_parser import PathsParser


def test_read_with_non_existent_local_file() -> None:
    """Проверяет обработку несуществующего локального файла."""
    with pytest.raises(FileDoesNotExistError):
        PathsParser.parse_and_validate_paths(["not_existent_file.txt"])


def test_read_with_unsupported_file_format(
    empty_local_file_with_unsupported_extention: Path,
) -> None:
    """Проверяет обработку файла с неподдерживаемым форматом."""
    with pytest.raises(UnsupportedExtensionError):
        PathsParser.parse_and_validate_paths(
            [str(empty_local_file_with_unsupported_extention)]
        )


def test_read_with_non_existent_remote_file() -> None:
    """Проверяет обработку несуществующего файла."""
    with pytest.raises(FileDoesNotExistError):
        PathsParser.parse_and_validate_paths(
            ["https://www.nnn.com/not_existent_file.txt"]
        )


def test_read_with_unsupported_remote_file_format() -> None:
    """Проверяет обработку файла с неподдерживаемым форматом."""
    with pytest.raises(UnsupportedExtensionError):
        PathsParser.parse_and_validate_paths(
            ["https://www.nnn.com/not_existent_file.odt"]
        )
