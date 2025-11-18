from dataclasses import dataclass
from datetime import date

from domain.statistics.daily_statistics import DailyStatistics


@dataclass
class ReportDTO:
    """DTO для представления отчета."""

    log_files_paths: list[str]
    total_requests_count: int
    average_response_size: float
    max_response_size: int
    percentile_of_response_size: float
    most_frequently_requested_resources: list[tuple[str, int]]
    response_codes_counter: dict[int, int]
    requests_per_date: dict[date, DailyStatistics]
    used_protocols: list[str]
