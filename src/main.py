import logging
import sys

from application.application import Application
from exceptions.application_errors import InvalidArgsError
from infrastructure.args_parser import ArgsParserWithCustomError

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger().setLevel(logging.INFO)

logger = logging.getLogger(__name__)


def main() -> None:
    """Точка входа приложения."""
    parser = ArgsParserWithCustomError(description="Обработка аргументов.")
    parser.add_argument(
        "-p",
        "--path",
        type=str,
        help="Путь к одному или нескольким NGINX лог-файлам",
        required=True,
        nargs="+",
    )
    parser.add_argument(
        "-o", "--output", type=str, help="Путь для сохранения статистики", required=True
    )
    parser.add_argument(
        "-f",
        "--format",
        type=str,
        help="необязательный параметр, указывающий на формат вывода результатов",
        default="json",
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
    try:
        args = parser.parse_args()
    except InvalidArgsError as e:
        logger.exception(e.msg)
        parser.print_help()
        sys.exit(e.exit_code)

    app = Application(args)
    app.run()


if __name__ == "__main__":
    main()
