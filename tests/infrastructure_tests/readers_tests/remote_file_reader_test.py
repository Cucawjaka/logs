from collections.abc import Callable, Generator

from application.interfaces.reader import IReader


def test_read_from_correct_remote_file(
    remote_file_reader_factory: Callable[[str], IReader],
) -> None:
    """Проверка обработки существующего локального файла."""
    reader: IReader = remote_file_reader_factory("http://example.com/access.log")

    log_generator: Generator = reader.read()

    assert isinstance(log_generator, Generator)
