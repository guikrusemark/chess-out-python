import pytest

from chess_out.board import Board
from chess_out.model import Color, Piece, PieceKind, Position


def square(notation: str) -> Position:
    return Position.parse(notation)


@pytest.mark.parametrize(
    ("kind", "source", "legal", "illegal"),
    [
        (PieceKind.KNIGHT, "d4", "f5", "d6"),
        (PieceKind.BISHOP, "d4", "a7", "d7"),
        (PieceKind.ROOK, "d4", "d8", "a7"),
        (PieceKind.QUEEN, "d4", "h8", "b5"),
        (PieceKind.KING, "d4", "e5", "d6"),
    ],
)
def test_piece_geometry(kind: PieceKind, source: str, legal: str, illegal: str) -> None:
    board = Board.empty()
    board.place(square(source), Piece(kind, Color.WHITE))

    assert board.can_move(square(source), square(legal))
    assert not board.can_move(square(source), square(illegal))


def test_sliding_paths_are_blocked_but_knights_jump() -> None:
    board = Board.empty()
    board.place(square("a1"), Piece(PieceKind.ROOK, Color.WHITE))
    board.place(square("a2"), Piece(PieceKind.PAWN, Color.BLACK))
    board.place(square("b1"), Piece(PieceKind.KNIGHT, Color.WHITE))

    assert not board.can_move(square("a1"), square("a8"))
    assert board.can_move(square("b1"), square("c3"))


def test_pawn_movement_and_attacks_are_distinct() -> None:
    board = Board.empty()
    board.place(square("e2"), Piece(PieceKind.PAWN, Color.WHITE))

    assert board.can_move(square("e2"), square("e4"))
    assert not board.can_move(square("e2"), square("f3"))
    assert board.attacks(square("e2"), square("f3"))

    board.place(square("f3"), Piece(PieceKind.PAWN, Color.BLACK))
    assert board.can_move(square("e2"), square("f3"))


def test_destinations_reject_friendly_pieces_and_kings() -> None:
    board = Board.empty()
    board.place(square("a1"), Piece(PieceKind.ROOK, Color.WHITE))
    board.place(square("a4"), Piece(PieceKind.PAWN, Color.WHITE))
    board.place(square("h1"), Piece(PieceKind.KING, Color.BLACK))

    assert not board.can_move(square("a1"), square("a4"))
    assert not board.can_move(square("a1"), square("h1"))
    assert board.attacks(square("a1"), square("a4"))


def test_board_move_validates_before_mutating() -> None:
    board = Board()

    with pytest.raises(ValueError, match="illegal"):
        board.move(square("e2"), square("e5"))

    assert board.piece_at(square("e2")) == Piece(PieceKind.PAWN, Color.WHITE)
    assert board.piece_at(square("e5")) is None
