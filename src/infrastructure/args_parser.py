import argparse

from exceptions.application_errors import InvalidArgsError


class ArgsParserWithCustomError(argparse.ArgumentParser):
    """Класс для парсинга аргумментов командной строки."""

    def error(self, message: str) -> None:
        """Вызывает ошибку при неверных аргументах командной строки.

        Args:
            message (str): сообщения об ошибке

        Raises:
            InvalidArgsError: неверные аргументы

        """
        raise InvalidArgsError(msg=message)
