from pathlib import Path

import pytest


@pytest.fixture
def local_file_with_logs(tmp_path: Path) -> Path:
    """Создает файл с логами до теста и удаляет после."""
    file_path: Path = tmp_path / "log.log"
    file_path.touch()

    lines: list[str] = [
        (
            "93.180.71.3 - - [17/May/2015:08:05:23 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 0 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
        ),
        (
            "93.180.71.3 - - [17/May/2015:08:05:32 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 1 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
        ),
        (
            "80.91.33.133 - - [17/May/2015:08:05:24 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 2 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.17)"'
        ),
        (
            "217.168.17.5 - - [18/May/2015:08:05:34 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 200 3 "-" '
            '"Debian APT-HTTP/1.3 (0.8.10.3)"'
        ),
        (
            "217.168.17.5 - - [18/May/2015:08:05:09 +0000] "
            '"GET /downloads/product_2 HTTP/1.1" 200 4 "-" '
            '"Debian APT-HTTP/1.3 (0.8.10.3)"'
        ),
        (
            "93.180.71.3 - - [18/May/2015:08:05:57 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 5 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
        ),
        (
            "217.168.17.5 - - [19/May/2015:08:05:02 +0000] "
            '"GET /downloads/product_2 HTTP/1.1" 404 6 "-" '
            '"Debian APT-HTTP/1.3 (0.8.10.3)"'
        ),
        (
            "217.168.17.5 - - [19/May/2015:08:05:42 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 404 7 "-" '
            '"Debian APT-HTTP/1.3 (0.8.10.3)"'
        ),
        (
            "80.91.33.133 - - [19/May/2015:08:05:01 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 8 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.17)"'
        ),
        (
            "93.180.71.3 - - [19/May/2015:08:05:27 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 9 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
        ),
        (
            "217.168.17.5 - - [19/May/2015:08:05:12 +0000] "
            '"GET /downloads/product_2 HTTP/1.1" 200 10 "-" "-"'
        ),
    ]

    with file_path.open("a", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")

    return file_path


@pytest.fixture
def empty_local_file(tmp_path: Path) -> Path:
    """Создает пустой файл до теста и удаляет после."""
    file_path: Path = tmp_path / "log.log"
    file_path.touch()

    return file_path


@pytest.fixture
def empty_local_file_with_unsupported_extention(tmp_path: Path) -> Path:
    """Создает файл с неподдерживаемым расширением до теста и удаляет после."""
    file_path: Path = tmp_path / "log.odt"
    file_path.touch()

    return file_path
