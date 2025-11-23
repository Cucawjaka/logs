from collections.abc import Callable, Generator

from pytest_mock import MockerFixture

from application.interfaces.reader import IReader


def test_read_from_correct_remote_file(
    remote_file_reader_factory: Callable[[str], IReader], mocker: MockerFixture
) -> None:
    """Проверка обработки существующего удаленного файла."""
    reader: IReader = remote_file_reader_factory("http://example.com/access.log")

    mock_response = mocker.Mock()
    mock_response.status_code = 200

    mocker.patch(
        "infrastructure.readers.remote_file_reader.requests.get",
        return_value=mock_response,
    )

    log_generator: Generator = reader.read()

    assert isinstance(log_generator, Generator)
