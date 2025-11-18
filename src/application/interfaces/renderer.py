from typing import Protocol

from application.dto.report import ReportDTO


class IRenderer(Protocol):
    """Интерфейс классов для сериализации."""

    def render(self, report: ReportDTO) -> str:
        """Сериализует статистику.

        Args:
            report (ReportDTO): DTO с отчетом

        Returns:
            str: текст

        """
        ...
