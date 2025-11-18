from typing import Protocol


class IPercentileCalculator(Protocol):
    """Интерфейс калькулятора для рассчета перцентиля."""

    def update(self, value: int) -> None:
        """Добавление нового значения в калькулятор.

        Args:
            value (int): число для добавления в массив

        """
        ...

    def calculate(self, percentile: int) -> float:
        """Рассчет перцентиля.

        Args:
            percentile (int): перцентиль для рассчета

        Returns:
            float: значение перцентиля

        """
        ...

    @property
    def average(self) -> float:
        """Рассчет среднего.

        Returns:
            float: среднее значение массива

        """
        ...
