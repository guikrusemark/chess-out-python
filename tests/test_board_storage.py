import pytest

from chess_out.board import Board
from chess_out.model import Color, Piece, PieceKind, Position


def square(notation: str) -> Position:
    return Position.parse(notation)


def test_standard_board_has_exact_layout() -> None:
    board = Board()

    assert (
        "".join(
            board.piece_at(square(f"{file_name}8")).symbol for file_name in "abcdefgh"
        )
        == "rnbqkbnr"
    )  # type: ignore[union-attr]
    assert (
        "".join(
            board.piece_at(square(f"{file_name}7")).symbol for file_name in "abcdefgh"
        )
        == "pppppppp"
    )  # type: ignore[union-attr]
    assert (
        "".join(
            board.piece_at(square(f"{file_name}2")).symbol for file_name in "abcdefgh"
        )
        == "PPPPPPPP"
    )  # type: ignore[union-attr]
    assert (
        "".join(
            board.piece_at(square(f"{file_name}1")).symbol for file_name in "abcdefgh"
        )
        == "RNBQKBNR"
    )  # type: ignore[union-attr]
    assert all(
        board.piece_at(Position(row, column)) is None
        for row in range(2, 6)
        for column in range(8)
    )


def test_empty_board_can_place_and_remove_pieces() -> None:
    board = Board.empty()
    queen = Piece(PieceKind.QUEEN, Color.WHITE)

    board.place(square("d4"), queen)
    assert board.piece_at(square("d4")) == queen
    assert board.find_king(Color.WHITE) is None

    board.place(square("d4"), None)
    assert board.piece_at(square("d4")) is None


def test_board_copy_is_independent() -> None:
    board = Board()
    clone = board.copy()

    clone.place(square("e2"), None)

    assert board.piece_at(square("e2")) == Piece(PieceKind.PAWN, Color.WHITE)
    assert clone.piece_at(square("e2")) is None


@pytest.mark.parametrize("position", [Position(), Position(-1, 0), Position(8, 7)])
def test_invalid_positions_are_rejected(position: Position) -> None:
    board = Board.empty()

    with pytest.raises(ValueError, match="outside"):
        board.piece_at(position)
    with pytest.raises(ValueError, match="outside"):
        board.place(position, None)


@pytest.mark.parametrize("position", [Position(0.5, 0), Position(0, "1")])
def test_non_integer_positions_are_rejected(position: Position) -> None:
    board = Board()

    assert not position.is_valid
    assert not board.can_move(position, Position.parse("a1"))
    with pytest.raises(ValueError, match="outside"):
        board.piece_at(position)
