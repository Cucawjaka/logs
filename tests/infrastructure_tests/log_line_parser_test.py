import logging
from datetime import datetime
from typing import TYPE_CHECKING

import pytest

from infrastructure.log_line_parser import LogLineParser

if TYPE_CHECKING:
    from domain.log import Log


def test_parse_correct(log_parser: LogLineParser) -> None:
    """Проверка создания объекта Log из строки."""
    log_line: str = (
        "93.180.71.3 - - [17/May/2015:08:05:23 +0000] "
        '"GET /downloads/product_1 HTTP/1.1" 304 0 "-" '
        '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
    )

    log: Log | None = log_parser.parse(log_line)

    assert log
    assert isinstance(log.time_local, datetime)


@pytest.mark.parametrize(
    "log_line",
    [
        (
            "93.180.71.3 - - [17/My/2015:08:05:23 +0000] "
            '"GET /downloads/product_1 HTTP/1.1" 304 0 "-" '
            '"Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)"'
        ),
        "wrong log line",
    ],
)
def test_parse_incorrect(
    caplog: pytest.LogCaptureFixture, log_parser: LogLineParser, log_line: str
) -> None:
    """Проверка обработки некорректных строк."""
    with caplog.at_level(logging.WARNING):
        log: Log | None = log_parser.parse(log_line)

    assert log is None
