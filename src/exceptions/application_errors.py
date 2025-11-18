from exceptions.program_error import ProgramError


class ApplicationError(ProgramError):
    """Базовое исключение уровня приложения."""


class FactoryError(ApplicationError):
    """Исключение при попытке создать несуществиющий обьект через фабрику."""

    def __init__(self, msg: str, exit_code: int = 2) -> None:
        super().__init__(msg, exit_code)


class InvalidDateFormatError(ApplicationError):
    """Исключение при некорректном формате даты."""

    def __init__(self, msg: str = "Invalid date format", exit_code: int = 2) -> None:
        super().__init__(msg, exit_code)


class InvalidDateIntervalError(ApplicationError):
    """Исключение, возникающее при некорректном временном интервале."""

    def __init__(
        self, msg: str = "From date is greater than to date", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class InvalidArgsError(ApplicationError):
    """Исключение, возникающее при лишних или недостающих аргументах."""

    def __init__(
        self, msg: str = "Required parameter is missing", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)
