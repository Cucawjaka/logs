from typing import TYPE_CHECKING

import pytest

from exceptions.application_errors import InvalidArgsError
from infrastructure.args_parser import ArgsParserWithCustomError

if TYPE_CHECKING:
    from argparse import Namespace


@pytest.mark.parametrize(
    "args_sequence",
    [
        (
            "--path",
            "logs/*.log",
            "--format",
            "markdown",
            "--output",
            "report.md",
            "--from",
            "2025-03-01",
            "--to",
            "2026-01-01",
        ),
        (
            "-p",
            "logs/*.log",
            "-f",
            "markdown",
            "-o",
            "report.md",
        ),
    ],
)
def test_parser_with_correct_args(
    args_parser: ArgsParserWithCustomError, args_sequence: str
) -> None:
    """Проверяет корректную обработку аргументов запуска."""
    args: Namespace = args_parser.parse_args(args_sequence)

    assert args.path == "logs/*.log"
    assert args.format == "markdown"
    assert args.output == "report.md"


@pytest.mark.parametrize(
    "args_sequence",
    [
        (
            "--path",
            "logs/*.log",
            "--format",
            "markdown",
            "--output",
            "report.md",
            "--from",
            "2025-03-01",
            "--to",
            "2026-01-01",
            "--input",
            "log.txt",
        ),
        (
            "-p",
            "logs/*.log",
            "-f",
            "markdown",
            "-o",
            "report.md",
            "--filter",
            "today",
        ),
    ],
)
def test_parser_with_unsupported_args(
    args_parser: ArgsParserWithCustomError, args_sequence: str
) -> None:
    """Проверяет вызов исключения при лишних аргументах."""
    with pytest.raises(InvalidArgsError):
        args_parser.parse_args(args_sequence)


@pytest.mark.parametrize(
    "args_sequence",
    [
        ("--format", "markdown", "--output", "report.md"),
        ("--path", "logs/*.log", "--output", "report.md"),
        ("--path", "logs/*.log", "--format", "markdown"),
        ("-f", "markdown", "-o", "report.md"),
        ("-p", "logs/*.log", "-o", "report.md"),
        ("-p", "logs/*.log", "-f", "markdown"),
    ],
)
def test_parser_without_necessary_args(
    args_parser: ArgsParserWithCustomError, args_sequence: str
) -> None:
    """Проверяет вызов исключения при лишних аргументах."""
    with pytest.raises(InvalidArgsError):
        args_parser.parse_args(args_sequence)
