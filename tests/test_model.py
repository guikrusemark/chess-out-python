import pytest

from chess_out.model import Color, Piece, PieceKind, Position


@pytest.mark.parametrize(
    ("notation", "expected"),
    [
        ("a8", Position(0, 0)),
        ("h8", Position(0, 7)),
        ("a1", Position(7, 0)),
        ("h1", Position(7, 7)),
        ("E4", Position(4, 4)),
    ],
)
def test_position_parsing(notation: str, expected: Position) -> None:
    assert Position.parse(notation) == expected
    assert str(expected) == notation.lower()


@pytest.mark.parametrize(
    "notation",
    ["", "a", "a0", "a9", "i1", "11", "a10", "Nf3", " e4"],
)
def test_invalid_position_notation(notation: str) -> None:
    position = Position.parse(notation)

    assert not position.is_valid
    assert str(position) == ""


def test_all_board_positions_round_trip() -> None:
    for file_name in "abcdefgh":
        for rank in "12345678":
            notation = file_name + rank
            assert str(Position.parse(notation)) == notation


def test_piece_symbols_follow_side() -> None:
    for kind in PieceKind:
        assert Piece(kind, Color.WHITE).symbol == kind.value
        assert Piece(kind, Color.BLACK).symbol == kind.value.lower()


def test_opponent_is_symmetric() -> None:
    assert Color.WHITE.opponent is Color.BLACK
    assert Color.BLACK.opponent is Color.WHITE
