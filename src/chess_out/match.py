"""Turn and end-state rules for a chess match."""

from __future__ import annotations

from chess_out.board import Board
from chess_out.model import (
    Color,
    MatchStatus,
    MoveResult,
    Piece,
    PieceKind,
    Position,
)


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

    def move(self, source: Position, destination: Position) -> MoveResult:
        if self.is_over:
            return MoveResult.GAME_OVER
        if not source.is_valid or not destination.is_valid or source == destination:
            return MoveResult.INVALID_POSITION

        piece = self.board.piece_at(source)
        target = self.board.piece_at(destination)
        if piece is None:
            return MoveResult.NO_PIECE
        if piece.color is not self.turn:
            return MoveResult.WRONG_SIDE
        if target is not None and target.color is self.turn:
            return MoveResult.FRIENDLY_DESTINATION
        if not self.board.can_move(source, destination):
            return MoveResult.ILLEGAL_MOVE

        candidate = self.board.copy()
        candidate.move_unchecked(source, destination)
        if candidate.is_in_check(self.turn):
            return MoveResult.SELF_CHECK

        moved_piece = candidate.piece_at(destination)
        if (
            moved_piece is not None
            and moved_piece.kind is PieceKind.PAWN
            and destination.row in {0, 7}
        ):
            candidate.place(destination, Piece(PieceKind.QUEEN, self.turn))

        self.board = candidate
        self.turn = self.turn.opponent
        self.status = self._calculate_status()
        return MoveResult.SUCCESS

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
