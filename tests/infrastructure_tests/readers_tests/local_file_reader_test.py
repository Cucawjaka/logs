from collections.abc import Callable, Generator
from datetime import date
from pathlib import Path

import pytest

from application.interfaces.reader import IReader
from domain.log import Log


def test_read_from_correct_local_file(
    local_file_reader_factory_with_mock_parser: Callable[[str], IReader],
    empty_local_file: Path,
) -> None:
    """Проверка обработки существующего локального файла."""
    reader: IReader = local_file_reader_factory_with_mock_parser(str(empty_local_file))

    log_generator: Generator[Log, None, None] = reader.read()

    assert isinstance(log_generator, Generator)


INVALID_LINES_QUANTITY = 2


def test_read_from_local_file_with_unvalid_lines(
    local_file_reader_factory: Callable[[str], IReader],
    local_file_with_invalid_lines: Path,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Проверка обработки существующего локального файла с некорректными строками."""
    reader: IReader = local_file_reader_factory(str(local_file_with_invalid_lines))

    log_generator: Generator[Log, None, None] = reader.read()

    with caplog.at_level("WARNING"):
        assert isinstance(next(log_generator), Log)
        assert isinstance(next(log_generator), Log)

        assert len(caplog.records) == INVALID_LINES_QUANTITY
    with pytest.raises(StopIteration):
        next(log_generator)


FILTERED_LOGS_QUANTITY = 3


def test_read_from_local_file_with_filters(
    local_file_reader_factory: Callable[[str], IReader],
    local_file_with_logs: Path,
) -> None:
    """Проверка обработки существующего локального файла с фильтрацией."""
    reader: IReader = local_file_reader_factory(str(local_file_with_logs))

    log_generator: Generator[Log, None, None] = reader.read(
        from_date=date(2015, 5, 18), to_date=date(2015, 5, 18)
    )

    assert len(list(log_generator)) == FILTERED_LOGS_QUANTITY
