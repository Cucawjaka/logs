import numpy as np


class NumpyCalculator:
    """Класс для рассчета перцентиля с помощью библиотеки numpy."""

    def __init__(self) -> None:
        self._array: list[float] = []

    def update(self, value: int) -> None:
        """Добавление нового значения в калькулятор.

        Args:
            value (int): число для добавления в массив

        """
        self._array.append(value)

    def calculate(self, percentile: int) -> float:
        """Рассчет перцентиля.

        Args:
            percentile (int): перцентиль для рассчета

        Returns:
            float: значение перцентиля

        """
        return float(np.percentile(self._array, percentile))

    @property
    def average(self) -> float:
        """Рассчет среднего.

        Returns:
            float: среднее значение массива

        """
        return float(np.mean(self._array))
