import pytest

from infrastructure.args_parser import ArgsParserWithCustomError
from infrastructure.log_line_parser import LogLineParser


@pytest.fixture
def log_parser() -> LogLineParser:
    """Обьект класса LogLineParser."""
    return LogLineParser()


@pytest.fixture
def args_parser() -> ArgsParserWithCustomError:
    """Возвращет парсер аргументов."""
    parser = ArgsParserWithCustomError(description="Обработка аргументов.")
    parser.add_argument(
        "-p",
        "--path",
        type=str,
        help="Путь к одному или нескольким NGINX лог-файлам",
        required=True,
    )
    parser.add_argument(
        "-o", "--output", type=str, help="Путь для сохранения статистики", required=True
    )
    parser.add_argument(
        "-f",
        "--format",
        type=str,
        help="обязательный параметр, указывающий на формат вывода результатов",
        choices=["json", "markdown", "adoc"],
        required=True,
    )
    parser.add_argument(
        "--from",
        type=str,
        help="Начальная временная точка",
        default=None,
        dest="from_date",
    )
    parser.add_argument(
        "--to", type=str, help="Конечная временная точка", default=None, dest="to_date"
    )
    return parser
