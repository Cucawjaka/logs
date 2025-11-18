import logging
from datetime import date

from application.dto.report import ReportDTO
from application.interfaces.reader import IReader
from domain.interfaces.percentile_calculator import IPercentileCalculator
from domain.statistics.statistics import Statistics

logger = logging.getLogger(__name__)


class LogProcessor:
    """Класс для обработки логов."""

    def __init__(
        self,
        calculator: IPercentileCalculator,
        log_readers: list[IReader],
    ) -> None:
        self._calculator: IPercentileCalculator = calculator
        self._log_readers: list[IReader] = log_readers

        self._statistics: Statistics = Statistics(calculator)

    def process(self, from_date: date | None, to_date: date | None) -> ReportDTO:
        """Обрабатывает логи, возвращает экземпляр ReportDTO.

        Args:
            from_date (date | None): начальная дата
            to_date (date | None): конечная дата

        Returns:
            ReportDTO: DTO с отчетом

        """
        logger.info("Начало обработки логов")
        for log_reader in self._log_readers:
            for log in log_reader.read(from_date, to_date):
                self._statistics.update(log)

        logger.info("Логи обработаны, финальный рассчет статистики")
        self._statistics.update_final()

        file_paths: list[str] = [log_reader.path for log_reader in self._log_readers]

        return ReportDTO(
            log_files_paths=file_paths,
            total_requests_count=self._statistics.total_requests_count,
            average_response_size=self._statistics.average_response_size,
            max_response_size=self._statistics.max_response_size,
            percentile_of_response_size=self._statistics.percentile_of_response_size,
            most_frequently_requested_resources=self._statistics.get_the_most_frequently_requested_resources(),
            response_codes_counter=self._statistics.response_codes_counter,
            requests_per_date=self._statistics.requests_per_date,
            used_protocols=self._statistics.used_protocols,
        )
