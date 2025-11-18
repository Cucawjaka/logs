import glob
import logging
from pathlib import Path

import requests

from exceptions.infrastructure_errors import (
    FileDoesNotExistError,
    UnsupportedExtensionError,
)
from utils.is_url import is_url

NOT_FOUND_ERROR_CODE = 404
SUPPORTED_EXTENSIONS = (".txt", ".log")
GLOB_ANY_SYMBOL = "*"

logger = logging.getLogger(__name__)


class PathsParser:
    """Класс для валидации и парсинга путей."""

    @staticmethod
    def parse_and_validate_paths(file_paths: list[str]) -> list[str]:
        """Валидирует и возвращает уникальные пути.

        Args:
            file_paths (list[str]): пути к локальным(с glob) и удаленным файлам

        Raises:
            UnsupportedExtensionError: формат файла не поддерживается
            FileDoesNotExistError: файл для анализа не существует

        Returns:
            list[str]: уникальные пути

        """
        valid_paths, files_with_unsupported_extensions, nonexistent_paths = (
            PathsParser._parse(file_paths)
        )

        if not valid_paths:
            if nonexistent_paths and not files_with_unsupported_extensions:
                raise FileDoesNotExistError
            if files_with_unsupported_extensions and not nonexistent_paths:
                raise UnsupportedExtensionError
            if nonexistent_paths and files_with_unsupported_extensions:
                raise FileDoesNotExistError

        for path in files_with_unsupported_extensions:
            logger.warning(f"Невалидный формат файла: {path}")
        for path in nonexistent_paths:
            logger.warning(f"Файл не существует: {path}")

        return sorted(valid_paths)

    @staticmethod
    def _parse(file_paths: list[str]) -> tuple[set[str], set[str], set[str]]:
        valid_paths: set[str] = set()
        unsupported: set[str] = set()
        nonexistent: set[str] = set()

        for path in file_paths:
            if is_url(path):
                PathsParser._process_url(
                    path,
                    valid_paths,
                    unsupported,
                    nonexistent,
                )
            else:
                PathsParser._process_local(path, valid_paths, unsupported, nonexistent)

        return valid_paths, unsupported, nonexistent

    @staticmethod
    def _process_url(
        url: str,
        valid_paths: set[str],
        unsupported: set[str],
        nonexistent: set[str],
    ) -> None:
        if not PathsParser._validate_url(url):
            unsupported.add(url)
        elif not PathsParser._check_url_existence(url):
            nonexistent.add(url)
        else:
            valid_paths.add(url)

    @staticmethod
    def _process_local(
        path: str,
        valid_paths: set[str],
        unsupported: set[str],
        nonexistent: set[str],
    ) -> None:
        if not PathsParser._validate_path_with_glob(path):
            unsupported.add(path)
            return

        parsed_paths = PathsParser._glob_parse(path)
        if not parsed_paths:
            nonexistent.add(path)
            return
        if not PathsParser._validate_parsed_paths(parsed_paths):
            unsupported.update(parsed_paths)

        for parsed in parsed_paths:
            if not PathsParser._validate_local_path(parsed):
                unsupported.add(parsed)
            elif not PathsParser._check_local_file_existence(parsed):
                nonexistent.add(parsed)
            else:
                valid_paths.add(parsed)

    @staticmethod
    def _glob_parse(str_path: str) -> list[str]:
        paths: list[str] = glob.glob(str_path, recursive=True)  # noqa: PTH207

        for path in paths:
            if Path(path).suffix not in SUPPORTED_EXTENSIONS:
                paths.remove(path)
                logger.warning(f"Невалидный формат файла {path}")

        return paths

    @staticmethod
    def _validate_path_with_glob(path: str) -> bool:
        path_with_glob: Path = Path(path)
        return (
            path_with_glob.suffix in SUPPORTED_EXTENSIONS
            or path_with_glob.suffix == GLOB_ANY_SYMBOL
        )

    @staticmethod
    def _validate_local_path(str_path: str) -> bool:
        path_with_glob: Path = Path(str_path)
        return path_with_glob.suffix in SUPPORTED_EXTENSIONS

    @staticmethod
    def _validate_parsed_paths(paths: list[str]) -> bool:
        return bool(
            paths
            and not all(Path(path).suffix not in SUPPORTED_EXTENSIONS for path in paths)
        )

    @staticmethod
    def _check_local_file_existence(path: str) -> bool:
        return Path(path).exists()

    @staticmethod
    def _check_url_existence(url: str) -> bool:
        with requests.head(url, timeout=10) as response:
            return response.status_code != NOT_FOUND_ERROR_CODE

    @staticmethod
    def _validate_url(url: str) -> bool:
        return url.endswith(SUPPORTED_EXTENSIONS)
