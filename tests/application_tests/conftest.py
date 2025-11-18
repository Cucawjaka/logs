from argparse import Namespace
from collections.abc import Callable
from pathlib import Path

import pytest
from pytest_mock import MockerFixture

from application.application import Application
from application.factories.reader import ReaderFactory
from application.factories.renderer import RendererFactory
from infrastructure.log_line_parser import LogLineParser


@pytest.fixture
def output_file(tmp_path: Path) -> Path:
    """Создает файл до теста и удаляет после."""
    file_path: Path = tmp_path / "report.json"
    file_path.touch()

    return file_path


@pytest.fixture
def application_factory_with_mock(
    mocker: MockerFixture,
) -> Callable[[Namespace], Application]:
    """Возвращает фабрику создания экземпляров класса Application."""
    mock_reader_factory = mocker.Mock(spec=ReaderFactory)
    mock_renderer_factory = mocker.Mock(spec=RendererFactory)
    mock_log_parser = mocker.Mock(spec=LogLineParser)

    def applicaiton(args: Namespace) -> Application:
        app: Application = Application(args)

        app._reader_factory = mock_reader_factory
        app._renderer_factory = mock_renderer_factory
        app._log_parser = mock_log_parser

        return app

    return applicaiton


@pytest.fixture
def application_factory() -> Callable[[Namespace], Application]:
    """Возвращает фабрику создания экземпляров класса Application."""

    def applicaiton(args: Namespace) -> Application:
        return Application(args)

    return applicaiton
