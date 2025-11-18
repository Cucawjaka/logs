class ProgramError(BaseException):
    """Базовое исключение приложения."""

    def __init__(self, msg: str, exit_code: int = 1) -> None:
        super().__init__(msg, exit_code)

        self.msg: str = msg
        self.exit_code: int = exit_code
