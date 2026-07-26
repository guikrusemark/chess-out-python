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

    def can_move(self, source: Position, destination: Position) -> bool:
        if not source.is_valid or not destination.is_valid or source == destination:
            return False
        piece = self.piece_at(source)
        target = self.piece_at(destination)
        if piece is None or (target is not None and target.color is piece.color):
            return False
        if target is not None and target.kind is PieceKind.KING:
            return False
        return self._matches_geometry(
            piece, source, destination, is_capture=target is not None
        )

    def attacks(self, source: Position, destination: Position) -> bool:
        if not source.is_valid or not destination.is_valid or source == destination:
            return False
        piece = self.piece_at(source)
        if piece is None:
            return False
        if piece.kind is PieceKind.PAWN:
            direction = -1 if piece.color is Color.WHITE else 1
            return (
                destination.row - source.row == direction
                and abs(destination.column - source.column) == 1
            )
        return self._matches_geometry(piece, source, destination, is_capture=True)

    def move(self, source: Position, destination: Position) -> None:
        if not self.can_move(source, destination):
            raise ValueError("illegal board move")
        piece = self.piece_at(source)
        if piece is None:
            raise ValueError("source square is empty")
        self.place(destination, piece)
        self.place(source, None)

    def is_in_check(self, color: Color) -> bool:
        king = self.find_king(color)
        if king is None:
            raise ValueError(f"{color.value} must have exactly one king")
        return any(
            piece.color is color.opponent and self.attacks(position, king)
            for position, piece in self.positions()
        )

    def _matches_geometry(
        self,
        piece: Piece,
        source: Position,
        destination: Position,
        *,
        is_capture: bool,
    ) -> bool:
        row_delta = destination.row - source.row
        column_delta = destination.column - source.column
        absolute_row = abs(row_delta)
        absolute_column = abs(column_delta)

        if piece.kind is PieceKind.PAWN:
            direction = -1 if piece.color is Color.WHITE else 1
            start_row = 6 if piece.color is Color.WHITE else 1
            if is_capture:
                return row_delta == direction and absolute_column == 1
            if column_delta != 0:
                return False
            if row_delta == direction:
                return True
            return (
                row_delta == 2 * direction
                and source.row == start_row
                and self._path_clear(source, destination)
            )
        if piece.kind is PieceKind.KNIGHT:
            return (absolute_row, absolute_column) in {(1, 2), (2, 1)}
        if piece.kind is PieceKind.KING:
            return max(absolute_row, absolute_column) == 1

        diagonal = absolute_row == absolute_column
        straight = row_delta == 0 or column_delta == 0
        if piece.kind is PieceKind.BISHOP:
            matches = diagonal
        elif piece.kind is PieceKind.ROOK:
            matches = straight
        else:
            matches = diagonal or straight
        return matches and self._path_clear(source, destination)

    def _path_clear(self, source: Position, destination: Position) -> bool:
        row_step = (destination.row > source.row) - (destination.row < source.row)
        column_step = (destination.column > source.column) - (
            destination.column < source.column
        )
        row = source.row + row_step
        column = source.column + column_step
        while (row, column) != (destination.row, destination.column):
            if self._squares[row][column] is not None:
                return False
            row += row_step
            column += column_step
        return True

    @staticmethod
    def _require_valid(position: Position) -> None:
        if not position.is_valid:
            raise ValueError("position is outside the board")
