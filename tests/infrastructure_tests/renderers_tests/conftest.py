import datetime

import pytest

from application.dto.report import ReportDTO
from application.interfaces.renderer import IRenderer
from domain.statistics.daily_statistics import DailyStatistics
from infrastructure.renderers.adoc_renderer import ADOCRenderer
from infrastructure.renderers.json_renderer import JSONRenderer
from infrastructure.renderers.markdown_renderer import MarkdownRenderer
from infrastructure.writers.file_writer import FileWriter


@pytest.fixture
def writter() -> FileWriter:
    """Возвращает экземпляр класса FileWritter."""
    return FileWriter()


@pytest.fixture
def json_renderer() -> IRenderer:
    """Возвращает экземпляр класса JsonRenderer."""
    return JSONRenderer()


@pytest.fixture
def adoc_renderer() -> IRenderer:
    """Возвращает экземпляр класса ADOCRenderer."""
    return ADOCRenderer()


@pytest.fixture
def markdown_renderer() -> IRenderer:
    """Возвращает экземпляр класса MarkdownRenderer."""
    return MarkdownRenderer()


@pytest.fixture
def report() -> ReportDTO:
    """Возвращает отчет для записи в файл."""
    return ReportDTO(
        log_files_paths=["log.log"],
        total_requests_count=11,
        average_response_size=5.0,
        max_response_size=10,
        percentile_of_response_size=9.5,
        most_frequently_requested_resources=[
            ("/downloads/product_1", 8),
            ("/downloads/product_2", 3),
        ],
        response_codes_counter={200: 3, 304: 6, 404: 2},
        requests_per_date={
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
        },
        used_protocols=["HTTP/1.1"],
    )
