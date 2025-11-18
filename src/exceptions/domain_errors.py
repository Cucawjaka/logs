from exceptions.program_error import ProgramError


class DomainError(ProgramError):
    """Базовое исключение доменного уровня."""


class WrongLogLineFormatError(DomainError):
    """Ошибка в формате строки лога."""

    def __init__(self, msg: str = "Невалидный формат строки") -> None:
        super().__init__(msg)
