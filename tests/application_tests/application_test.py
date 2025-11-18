import datetime
from argparse import Namespace
from collections.abc import Callable
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

from application.application import Application
from domain.statistics.daily_statistics import DailyStatistics
from exceptions.application_errors import (
    InvalidDateFormatError,
    InvalidDateIntervalError,
)
from exceptions.infrastructure_errors import (
    OutputFileAlreadyExistsError,
    UnsupportedExtensionError,
)

if TYPE_CHECKING:
    from application.dto.report import ReportDTO


@pytest.mark.parametrize(
    ("from_date", "to_date"),
    [("today", None), (None, '2025.01.01 10:30"')],
)
def test_invalid_date_format(
    application_factory_with_mock: Callable[[Namespace], Application],
    from_date: str,
    to_date: str,
) -> None:
    """Проверка негативных сценариев парсинга даты."""
    args: Namespace = Namespace(from_date=from_date, to_date=to_date)

    application: Application = application_factory_with_mock(args)

    with pytest.raises(InvalidDateFormatError):
        application._parse_date(args.from_date, args.to_date)


def test_invalid_date_interval(
    application_factory_with_mock: Callable[[Namespace], Application],
) -> None:
    """Проверка корректной обработки неправильного интервала дат."""
    args: Namespace = Namespace(from_date="2015-03-03", to_date="2015-02-02")

    application: Application = application_factory_with_mock(args)

    with pytest.raises(InvalidDateIntervalError):
        application._parse_date(args.from_date, args.to_date)


@pytest.mark.parametrize(
    ("format_", "output"),
    [("text", ".txt"), ("json", ".txt")],
)
def test_invalid_output_format(
    application_factory_with_mock: Callable[[Namespace], Application],
    format_: str,
    output: str,
) -> None:
    """Проверка обработки неподдерживаемого формата файла."""
    args: Namespace = Namespace(format=format_, output=output)

    application: Application = application_factory_with_mock(args)

    with pytest.raises(UnsupportedExtensionError):
        application._validate_output(args.output, args.format)


def test_validate_output_negative(
    application_factory_with_mock: Callable[[Namespace], Application], output_file: Path
) -> None:
    """Проверяет валидацию некорректного файла для вывода."""
    args: Namespace = Namespace(format="json", output=str(output_file))

    application: Application = application_factory_with_mock(args)

    with pytest.raises(OutputFileAlreadyExistsError):
        application._validate_output(args.output, args.format)


EXPECTED_TOTAL_REQUESTS_COUNT = 11
EXPECTED_AVERAGE_RESPONSE_SIZE = 5.0
EXPECTED_MAX_RESPONSE_SIZE = 10
EXPECTED_PERCENTILE_OF_RESPONSE_SIZE = 9.5


def test_statistics_calculating(
    application_factory: Callable[[Namespace], Application], local_file_with_logs: Path
) -> None:
    """Проверка рассчета статистики на основании локального файла."""
    args: Namespace = Namespace(path=[str(local_file_with_logs)])
    application: Application = application_factory(args)

    report: ReportDTO = application._calculate_statistics(from_date=None, to_date=None)

    assert report.log_files_paths == ["log.log"]
    assert report.total_requests_count == EXPECTED_TOTAL_REQUESTS_COUNT
    assert report.average_response_size == EXPECTED_AVERAGE_RESPONSE_SIZE
    assert report.max_response_size == EXPECTED_MAX_RESPONSE_SIZE
    assert report.percentile_of_response_size == EXPECTED_PERCENTILE_OF_RESPONSE_SIZE
    assert report.most_frequently_requested_resources == [
        ("/downloads/product_1", 8),
        ("/downloads/product_2", 3),
    ]
    assert report.response_codes_counter == {200: 3, 304: 6, 404: 2}
    assert report.requests_per_date == {
        datetime.date(2015, 5, 17): DailyStatistics(
            date=datetime.datetime(2015, 5, 17, 8, 5, 23, tzinfo=datetime.UTC),
            total_requests_count=3,
            total_requests_percentage=27.27,
        ),
        datetime.date(2015, 5, 18): DailyStatistics(
            date=datetime.datetime(2015, 5, 18, 8, 5, 34, tzinfo=datetime.UTC),
            total_requests_count=3,
            total_requests_percentage=27.27,
        ),
        datetime.date(2015, 5, 19): DailyStatistics(
            date=datetime.datetime(2015, 5, 19, 8, 5, 2, tzinfo=datetime.UTC),
            total_requests_count=5,
            total_requests_percentage=45.45,
        ),
    }
    assert report.used_protocols == ["HTTP/1.1"]
