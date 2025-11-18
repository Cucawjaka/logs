from domain.log import Log
from domain.statistics.statistics import Statistics
from infrastructure.calculators.numpy_calculator import NumpyCalculator


def test_update(log: Log) -> None:
    """Тестирует обновление статистики."""
    calculator: NumpyCalculator = NumpyCalculator()
    statistics: Statistics = Statistics(calculator)

    statistics.update(log)

    assert statistics.average_response_size == 0
    assert statistics._request_count == 1
    assert statistics._max_response_size == 0
    assert statistics._response_codes_counter == {304: 1}
    assert statistics._resources == {"/downloads/product_1": 1}
    assert statistics._used_protocols == {"HTTP/1.1": None}
