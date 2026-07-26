"""Chess board storage and movement rules."""

from __future__ import annotations

from collections.abc import Iterator

from chess_out.model import Color, Piece, PieceKind, Position


class Board:
    """An eight-by-eight chess board."""

    def __init__(self, *, standard: bool = True) -> None:
        self._squares: list[list[Piece | None]] = [
            [None for _ in range(8)] for _ in range(8)
        ]
        if standard:
            self._place_starting_pieces()

    @classmethod
    def empty(cls) -> Board:
        return cls(standard=False)

    def _place_starting_pieces(self) -> None:
        back_rank = (
            PieceKind.ROOK,
            PieceKind.KNIGHT,
            PieceKind.BISHOP,
            PieceKind.QUEEN,
            PieceKind.KING,
            PieceKind.BISHOP,
            PieceKind.KNIGHT,
            PieceKind.ROOK,
        )
        for column, kind in enumerate(back_rank):
            self._squares[0][column] = Piece(kind, Color.BLACK)
            self._squares[7][column] = Piece(kind, Color.WHITE)
        for column in range(8):
            self._squares[1][column] = Piece(PieceKind.PAWN, Color.BLACK)
            self._squares[6][column] = Piece(PieceKind.PAWN, Color.WHITE)

    def piece_at(self, position: Position) -> Piece | None:
        self._require_valid(position)
        return self._squares[position.row][position.column]

    def place(self, position: Position, piece: Piece | None) -> None:
        self._require_valid(position)
        self._squares[position.row][position.column] = piece

    def positions(self) -> Iterator[tuple[Position, Piece]]:
        for row in range(8):
            for column in range(8):
                piece = self._squares[row][column]
                if piece is not None:
                    yield Position(row, column), piece

    def find_king(self, color: Color) -> Position | None:
        for position, piece in self.positions():
            if piece == Piece(PieceKind.KING, color):
                return position
        return None

    def copy(self) -> Board:
        clone = Board.empty()
        clone._squares = [row.copy() for row in self._squares]
        return clone

    @staticmethod
    def _require_valid(position: Position) -> None:
        if not position.is_valid:
            raise ValueError("position is outside the board")
