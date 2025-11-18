from pathlib import Path

from pytest_regressions.file_regression import FileRegressionFixture

from application.dto.report import ReportDTO
from application.interfaces.renderer import IRenderer
from infrastructure.writers.file_writer import FileWriter


def test_json_render(
    markdown_renderer: IRenderer,
    report: ReportDTO,
    writter: FileWriter,
    empty_local_file: Path,
    file_regression: FileRegressionFixture,
) -> None:
    """Тестирует форматирование и запись в файл .ad."""
    writter.write(str(empty_local_file), markdown_renderer.render(report))
    file_regression.check(empty_local_file.read_text(), extension=".md")
