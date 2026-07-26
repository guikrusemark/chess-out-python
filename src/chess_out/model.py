"""Shared values for the chess model."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto


class Color(Enum):
    """The two sides in a chess match."""

    WHITE = "White"
    BLACK = "Black"

    @property
    def opponent(self) -> Color:
        return Color.BLACK if self is Color.WHITE else Color.WHITE


class PieceKind(Enum):
    """Piece types and their uppercase board symbols."""

    PAWN = "P"
    KNIGHT = "N"
    BISHOP = "B"
    ROOK = "R"
    QUEEN = "Q"
    KING = "K"


@dataclass(frozen=True, slots=True)
class Piece:
    """A colored chess piece."""

    kind: PieceKind
    color: Color

    @property
    def symbol(self) -> str:
        symbol = self.kind.value
        return symbol if self.color is Color.WHITE else symbol.lower()


@dataclass(frozen=True, slots=True)
class Position:
    """A board position, with row zero representing rank eight."""

    row: int = -1
    column: int = -1

    @property
    def is_valid(self) -> bool:
        return (
            type(self.row) is int
            and type(self.column) is int
            and 0 <= self.row < 8
            and 0 <= self.column < 8
        )

    @classmethod
    def parse(cls, notation: str) -> Position:
        normalized = notation.lower()
        if (
            len(normalized) != 2
            or normalized[0] not in "abcdefgh"
            or normalized[1] not in "12345678"
        ):
            return cls()
        return cls(8 - int(normalized[1]), ord(normalized[0]) - ord("a"))

    def __str__(self) -> str:
        if not self.is_valid:
            return ""
        return f"{chr(ord('a') + self.column)}{8 - self.row}"


class MoveResult(Enum):
    """All observable outcomes of an attempted move."""

    SUCCESS = auto()
    GAME_OVER = auto()
    NO_PIECE = auto()
    WRONG_SIDE = auto()
    FRIENDLY_DESTINATION = auto()
    ILLEGAL_MOVE = auto()
    SELF_CHECK = auto()


class MatchStatus(Enum):
    """The state of the side whose turn it is."""

    PLAYING = auto()
    CHECK = auto()
    CHECKMATE = auto()
    STALEMATE = auto()
