import argparse
import logging

logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    """Точка входа приложения."""
    parser = argparse.ArgumentParser(description="Обработка аргументов.")
    parser.add_argument(
        "-p",
        "--path",
        type=str,
        help="Путь к одному или нескольким NGINX лог-файлам",
        required=True,
    )
    parser.add_argument(
        "-o", "--output", type=str, help="Путь для сохранения лабиринта", required=True
    )
    parser.add_argument(
        "-f", "--format", type=str, help="Начальная точка маршрута", required=True
    )
    parser.add_argument(
        "--from", type=str, help="Конечная точка маршрута", default=None
    )
    parser.add_argument("--to", type=str, help="Конечная точка маршрута", default=None)

    args = parser.parse_args()

    print(args)


if __name__ == "__main__":
    main()
