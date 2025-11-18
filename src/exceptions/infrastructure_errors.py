from exceptions.program_error import ProgramError


class InfrastructureError(ProgramError):
    """Базовое исключение уровня инфраструктуры."""


class UnsupportedExtensionError(InfrastructureError):
    """Исключение неверного формата файла."""

    def __init__(
        self, msg: str = "File has unsupported extension", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class FileDoesNotExistError(InfrastructureError):
    """Исключение несуществующего файла."""

    def __init__(
        self, msg: str = "Input file does not exist", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class OutputFileAlreadyExistsError(InfrastructureError):
    """Исключение возникающее, если файл для вывода уже существует."""

    def __init__(
        self, msg: str = "Output file already exists", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)


class DirectoryPermissionError(InfrastructureError):
    """Ошибка прав доступа."""

    def __init__(
        self, msg: str = "Directory is not writable", exit_code: int = 2
    ) -> None:
        super().__init__(msg, exit_code)
