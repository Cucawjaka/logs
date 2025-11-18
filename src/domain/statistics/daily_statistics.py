from dataclasses import dataclass, field
from datetime import datetime

from domain.statistics.weekday import Weekday


@dataclass
class DailyStatistics:
    """Класс для представления статистики по дням."""

    date: datetime
    weekday: Weekday = field(init=False)
    total_requests_count: int = 1
    total_requests_percentage: float = 0.0

    def __post_init__(self) -> None:
        self.weekday = Weekday(self.date.strftime("%A"))

    def incr_requests_count(self) -> None:
        """Увеличивает счетчик дневных запросов."""
        self.total_requests_count += 1

    def update_requests_percentage(self, total_requests: int) -> None:
        """Обновляет процент запросов."""
        self.total_requests_percentage = round(
            self.total_requests_count / total_requests * 100, 2
        )
