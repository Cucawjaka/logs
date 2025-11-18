import heapq
from collections import defaultdict
from datetime import date

from domain.interfaces.percentile_calculator import IPercentileCalculator
from domain.log import Log
from domain.statistics.daily_statistics import DailyStatistics

THE_MOST_FREQUENTLY_REQUESTED_RESOURCES_QUANTITY = 10
PERCENTILE = 95


class Statistics:
    """Класс для представления статистики."""

    def __init__(self, calculator: IPercentileCalculator) -> None:
        self._calculator: IPercentileCalculator = calculator
        self._request_count: int = 0
        self._max_response_size: int = 0
        self._response_codes_counter: dict[int, int] = defaultdict(int)
        self._resources: dict[str, int] = defaultdict(int)
        self._used_protocols: dict[str, None] = defaultdict(None)
        self._requests_per_date: dict[date, DailyStatistics] = {}

    def update(self, log: Log) -> None:
        """Обновляет статистику.

        Args:
            log (Log): лог для обновления статистики

        """
        self._request_count += 1

        if log.time_local.date() in self._requests_per_date:
            self._requests_per_date[log.time_local.date()].incr_requests_count()
        else:
            self._requests_per_date[log.time_local.date()] = DailyStatistics(
                log.time_local
            )

        self._max_response_size = max(self._max_response_size, log.body_bytes_sent)
        self._calculator.update(log.body_bytes_sent)
        self._response_codes_counter[log.status] += 1
        self._resources[log.get_resource()] += 1
        self._used_protocols[log.get_protocol()] = None

    def update_final(self) -> None:
        """Рассчет процентов дневных запросов и сортировка кодов ответа."""
        for daily_request in self._requests_per_date.values():
            daily_request.update_requests_percentage(self._request_count)
        self._response_codes_counter = dict(
            sorted(
                self._response_codes_counter.items(),
                key=lambda item: item[1],
                reverse=True,
            )
        )

        self._requests_per_date = dict(
            sorted(
                self._requests_per_date.items(),
                key=lambda item: item[1].date,
            )
        )

    @property
    def total_requests_count(self) -> int:
        """Общее количество запросов."""
        return self._request_count

    @property
    def average_response_size(self) -> float:
        """Средний размер ответа."""
        return round(self._calculator.average, 2)

    @property
    def max_response_size(self) -> int:
        """Максимальный размер ответа."""
        return self._max_response_size

    @property
    def percentile_of_response_size(self) -> float:
        """Перцентиль размера ответа от сервера."""
        return round(self._calculator.calculate(PERCENTILE), 2)

    @property
    def requests_per_date(self) -> dict[date, DailyStatistics]:
        """Статистика по ежедневным запросам."""
        return self._requests_per_date

    @property
    def response_codes_counter(self) -> dict[int, int]:
        """Коды ответа и их количество."""
        return self._response_codes_counter

    @property
    def used_protocols(self) -> list[str]:
        """Список уникальных протоколов."""
        return list(self._used_protocols.keys())

    def get_the_most_frequently_requested_resources(self) -> list[tuple[str, int]]:
        """Возвращает топ-10 наиболее часто запрашиваемых ресурсов.

        Returns:
            list[tuple[str, int]]: ресурс и количество запросов к нему

        """
        heap: list[tuple[int, str]] = []
        for k, v in self._resources.items():
            heapq.heappush(heap, (-v, k))

        return [
            (resource, -request_count)
            for request_count, resource in heap[
                :THE_MOST_FREQUENTLY_REQUESTED_RESOURCES_QUANTITY
            ]
        ]
