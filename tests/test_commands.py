import pytest

from chess_out.commands import CommandType, parse_command
from chess_out.model import Position


@pytest.mark.parametrize(
    ("raw", "source", "destination"),
    [
        ("e2 e4", "e2", "e4"),
        ("e2e4", "e2", "e4"),
        (" E2 E4 ", "e2", "e4"),
        ("e2\t e4\r", "e2", "e4"),
        ("a1 a1", "a1", "a1"),
    ],
)
def test_parse_move_forms(raw: str, source: str, destination: str) -> None:
    command = parse_command(raw)

    assert command.type is CommandType.MOVE
    assert command.source == Position.parse(source)
    assert command.destination == Position.parse(destination)


@pytest.mark.parametrize("raw", ["help", "HELP", " h ", "?"])
def test_parse_help_aliases(raw: str) -> None:
    assert parse_command(raw).type is CommandType.HELP


@pytest.mark.parametrize("raw", ["quit", "QUIT", " q "])
def test_parse_quit_aliases(raw: str) -> None:
    assert parse_command(raw).type is CommandType.QUIT


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "Nf3",
        "e2-e4",
        "e 2 e 4",
        "e2 e4 now",
        "a0 a1",
        "i2 i4",
        "e2e",
        "e2e40",
    ],
)
def test_reject_invalid_commands(raw: str) -> None:
    command = parse_command(raw)

    assert command.type is CommandType.INVALID
    assert not command.source.is_valid
    assert not command.destination.is_valid
