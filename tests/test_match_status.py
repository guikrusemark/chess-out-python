import pytest

from chess_out.board import Board
from chess_out.match import Match
from chess_out.model import Color, MatchStatus, Piece, PieceKind, Position


def custom_match(pieces: dict[str, Piece], turn: Color = Color.WHITE) -> Match:
    board = Board.empty()
    for notation, piece in pieces.items():
        board.place(Position.parse(notation), piece)
    return Match(board, turn)


WHITE_KING = Piece(PieceKind.KING, Color.WHITE)
WHITE_QUEEN = Piece(PieceKind.QUEEN, Color.WHITE)
BLACK_KING = Piece(PieceKind.KING, Color.BLACK)


def test_initial_match_is_playing_with_white_to_move() -> None:
    match = Match()

    assert match.turn is Color.WHITE
    assert match.status is MatchStatus.PLAYING
    assert match.winner is None


def test_custom_position_detects_checkmate() -> None:
    match = custom_match(
        {"c6": WHITE_KING, "b7": WHITE_QUEEN, "a8": BLACK_KING},
        Color.BLACK,
    )

    assert match.status is MatchStatus.CHECKMATE
    assert match.winner is Color.WHITE


def test_custom_position_detects_stalemate() -> None:
    match = custom_match(
        {"c6": WHITE_KING, "b6": WHITE_QUEEN, "a8": BLACK_KING},
        Color.BLACK,
    )

    assert match.status is MatchStatus.STALEMATE
    assert match.winner is None


@pytest.mark.parametrize(
    "pieces",
    [
        {},
        {"e1": WHITE_KING},
        {"e1": WHITE_KING, "d1": WHITE_KING, "e8": BLACK_KING},
    ],
)
def test_custom_match_requires_one_king_per_side(
    pieces: dict[str, Piece],
) -> None:
    with pytest.raises(ValueError, match="king"):
        custom_match(pieces)
