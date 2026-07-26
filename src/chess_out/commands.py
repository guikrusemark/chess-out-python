"""Parsing for terminal chess commands."""

from dataclasses import dataclass
from enum import Enum, auto

from chess_out.model import Position


class CommandType(Enum):
    MOVE = auto()
    HELP = auto()
    QUIT = auto()
    INVALID = auto()


@dataclass(frozen=True, slots=True)
class Command:
    type: CommandType
    source: Position = Position()
    destination: Position = Position()


def parse_command(raw: str) -> Command:
    """Parse a move or one of the supported game commands."""
    normalized = raw.strip().lower()
    if normalized in {"help", "h", "?"}:
        return Command(CommandType.HELP)
    if normalized in {"quit", "q"}:
        return Command(CommandType.QUIT)

    parts = normalized.split()
    if len(parts) == 1 and len(parts[0]) == 4:
        parts = [parts[0][:2], parts[0][2:]]
    if len(parts) != 2:
        return Command(CommandType.INVALID)

    source, destination = map(Position.parse, parts)
    if not source.is_valid or not destination.is_valid:
        return Command(CommandType.INVALID)
    return Command(CommandType.MOVE, source, destination)
