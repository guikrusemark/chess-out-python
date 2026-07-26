"""Turn and end-state rules for a chess match."""

from __future__ import annotations

from chess_out.board import Board
from chess_out.model import Color, MatchStatus, PieceKind, Position


class Match:
    """A chess match with alternating turns."""

    def __init__(self, board: Board | None = None, turn: Color = Color.WHITE) -> None:
        self.board = board.copy() if board is not None else Board()
        self.turn = turn
        self._validate_kings()
        self.status = self._calculate_status()

    @property
    def winner(self) -> Color | None:
        if self.status is MatchStatus.CHECKMATE:
            return self.turn.opponent
        return None

    @property
    def is_over(self) -> bool:
        return self.status in {MatchStatus.CHECKMATE, MatchStatus.STALEMATE}

    def _validate_kings(self) -> None:
        for color in Color:
            kings = sum(
                piece.kind is PieceKind.KING and piece.color is color
                for _, piece in self.board.positions()
            )
            if kings != 1:
                raise ValueError(f"{color.value} must have exactly one king")

    def _calculate_status(self) -> MatchStatus:
        in_check = self.board.is_in_check(self.turn)
        if self._has_legal_move(self.turn):
            return MatchStatus.CHECK if in_check else MatchStatus.PLAYING
        return MatchStatus.CHECKMATE if in_check else MatchStatus.STALEMATE

    def _has_legal_move(self, color: Color) -> bool:
        for source, piece in self.board.positions():
            if piece.color is not color:
                continue
            for row in range(8):
                for column in range(8):
                    destination = Position(row, column)
                    if self.board.can_move(source, destination) and self._is_safe_move(
                        source, destination, color
                    ):
                        return True
        return False

    def _is_safe_move(
        self, source: Position, destination: Position, color: Color
    ) -> bool:
        candidate = self.board.copy()
        candidate.move_unchecked(source, destination)
        return not candidate.is_in_check(color)
