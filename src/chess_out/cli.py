"""Interactive terminal entry point."""

from __future__ import annotations

import sys
from collections.abc import Sequence
from importlib.metadata import version
from typing import TextIO

from chess_out.commands import CommandType, parse_command
from chess_out.match import Match
from chess_out.model import Color, MoveResult
from chess_out.presenter import (
    HELP,
    INVALID_INPUT,
    WELCOME,
    move_error,
    render_match,
)

GOODBYE = "Goodbye!\n"
INPUT_CLOSED = "Input closed. Goodbye!\n"


def run_game(input_stream: TextIO, output_stream: TextIO) -> int:
    """Run one terminal match using the provided text streams."""
    output_stream.write(WELCOME)
    names: dict[Color, str] = {}

    for color in Color:
        while color not in names:
            _prompt(output_stream, f"{color.value} player name (or quit): ")
            raw_name = input_stream.readline()
            if raw_name == "":
                output_stream.write(INPUT_CLOSED)
                return 0

            name = raw_name.strip()
            if name.lower() == "quit":
                output_stream.write(GOODBYE)
                return 0
            if not name:
                output_stream.write("Name cannot be empty.\n")
                continue
            if any(
                ord(character) < 0x20 or ord(character) == 0x7F for character in name
            ):
                output_stream.write("Name cannot contain control characters.\n")
                continue
            names[color] = name

    match = Match()
    output_stream.write(render_match(match, names[Color.WHITE], names[Color.BLACK]))
    while not match.is_over:
        current_name = names[match.turn]
        _prompt(output_stream, f"{current_name} ({match.turn.value})> ")
        raw_command = input_stream.readline()
        if raw_command == "":
            output_stream.write(INPUT_CLOSED)
            return 0

        command = parse_command(raw_command)
        if command.type is CommandType.QUIT:
            output_stream.write(GOODBYE)
            return 0
        if command.type is CommandType.HELP:
            output_stream.write(HELP)
            continue
        if command.type is CommandType.INVALID:
            output_stream.write(INVALID_INPUT)
            continue

        result = match.move(command.source, command.destination)
        if result is not MoveResult.SUCCESS:
            output_stream.write(move_error(result))
            continue
        output_stream.write(render_match(match, names[Color.WHITE], names[Color.BLACK]))
    return 0


def _prompt(output_stream: TextIO, text: str) -> None:
    output_stream.write(text)
    output_stream.flush()


def main(argv: Sequence[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else list(argv)
    if arguments == ["--version"]:
        print(f"chess-out {version('chess-out-python')}")
        return 0

    try:
        return run_game(sys.stdin, sys.stdout)
    except Exception as error:
        print(f"Fatal error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
