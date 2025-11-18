import logging
import sys
from argparse import Namespace
from datetime import date, datetime
from pathlib import Path
from typing import TYPE_CHECKING

from application.dto.report import ReportDTO
from application.factories.reader import ReaderFactory
from application.factories.renderer import RendererFactory
from application.log_processor import LogProcessor
from exceptions.application_errors import (
    InvalidDateFormatError,
    InvalidDateIntervalError,
)
from exceptions.infrastructure_errors import (
    OutputFileAlreadyExistsError,
    UnsupportedExtensionError,
)
from exceptions.program_error import ProgramError
from infrastructure.calculators.numpy_calculator import NumpyCalculator
from infrastructure.log_line_parser import LogLineParser
from infrastructure.writers.file_writer import FileWriter

if TYPE_CHECKING:
    from application.interfaces.base_factory import BaseFactory
    from application.interfaces.reader import IReader
    from application.interfaces.renderer import IRenderer
    from domain.interfaces.percentile_calculator import IPercentileCalculator


FILE_EXTENSIONS = {"markdown": ".md", "adoc": ".ad", "json": ".json"}

logger = logging.getLogger(__name__)


class Application:
    """Класс для запуска приложения."""

    def __init__(self, args: Namespace) -> None:
        self._args: Namespace = args
        self._reader_factory: ReaderFactory = ReaderFactory()
        self._renderer_factory: BaseFactory = RendererFactory()
        self._log_parser: LogLineParser = LogLineParser()

    def _validate_output(self, output_path: str, output_format: str) -> None:
        """Валидирует формат выводимого файла.

        Args:
            output_path (str): путь к файлу для записи отчета
            output_format (str): формат файла для отчета

        Raises:
            OutputFileAlreadyExistsError: файл уже существует
            UnsupportedExtensionError: расширение файла не поддерживается

        """
        path: Path = Path(output_path)

        if path.exists():
            raise OutputFileAlreadyExistsError

        if (
            output_format not in FILE_EXTENSIONS
            or FILE_EXTENSIONS[output_format] != path.suffix
        ):
            raise UnsupportedExtensionError

    def _parse_date(
        self, from_date_str: str, to_date_str: str
    ) -> tuple[date | None, date | None]:
        """Функция создания объектов date из аргументов."""
        try:
            from_date: date | None = (
                datetime.fromisoformat(from_date_str).date() if from_date_str else None
            )
            to_date: date | None = (
                datetime.fromisoformat(to_date_str).date() if to_date_str else None
            )
        except ValueError:
            raise InvalidDateFormatError from None

        if from_date and to_date and from_date > to_date:
            raise InvalidDateIntervalError

        return from_date, to_date

    def _calculate_statistics(
        self, from_date: date | None, to_date: date | None
    ) -> ReportDTO:
        readers: list[IReader] = self._reader_factory.create(
            self._log_parser, self._args.path
        )
        calculator: IPercentileCalculator = NumpyCalculator()
        log_processor: LogProcessor = LogProcessor(
            calculator=calculator, log_readers=readers
        )
        return log_processor.process(from_date, to_date)

    def _write_report(self, report: ReportDTO) -> None:
        logger.info("Форматирование и запись отчета в файл")
        renderer: IRenderer = self._renderer_factory.create(self._args.format)
        writer: FileWriter = FileWriter()
        writer.write(self._args.output, renderer.render(report))

    def run(self) -> None:
        """Запуск приложения."""
        logger.info("Запуск приложения")
        try:
            from_date, to_date = self._parse_date(
                self._args.from_date, self._args.to_date
            )
            self._validate_output(self._args.output, self._args.format)

            report: ReportDTO = self._calculate_statistics(from_date, to_date)
            self._write_report(report)
            logger.info("Успешное завершение работы приложения")

        except ProgramError as e:
            logger.exception(e.msg)
            sys.exit(e.exit_code)
