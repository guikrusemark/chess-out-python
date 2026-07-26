import pytest

from chess_out.board import Board
from chess_out.match import Match
from chess_out.model import Color, MoveResult, Piece, PieceKind, Position


def square(notation: str) -> Position:
    return Position.parse(notation)


def custom_match(pieces: dict[str, Piece], turn: Color = Color.WHITE) -> Match:
    board = Board.empty()
    for notation, piece in pieces.items():
        board.place(square(notation), piece)
    return Match(board, turn)


def test_successful_moves_alternate_turns() -> None:
    match = Match()

    assert match.move(square("e2"), square("e4")) is MoveResult.SUCCESS
    assert match.turn is Color.BLACK
    assert match.move(square("e7"), square("e5")) is MoveResult.SUCCESS
    assert match.turn is Color.WHITE


@pytest.mark.parametrize(
    ("source", "destination", "expected"),
    [
        (Position(), square("a1"), MoveResult.ILLEGAL_MOVE),
        (square("a1"), square("a1"), MoveResult.ILLEGAL_MOVE),
        (square("b2"), square("b3"), MoveResult.NO_PIECE),
        (square("a8"), square("a7"), MoveResult.WRONG_SIDE),
        (square("a1"), square("e1"), MoveResult.FRIENDLY_DESTINATION),
        (square("a1"), square("b2"), MoveResult.ILLEGAL_MOVE),
    ],
)
def test_move_rejection_precedence(
    source: Position, destination: Position, expected: MoveResult
) -> None:
    match = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "a1": Piece(PieceKind.ROOK, Color.WHITE),
            "e8": Piece(PieceKind.KING, Color.BLACK),
            "a8": Piece(PieceKind.ROOK, Color.BLACK),
        }
    )

    assert match.move(source, destination) is expected
    assert match.turn is Color.WHITE


def test_self_check_rejection_restores_board() -> None:
    match = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "e2": Piece(PieceKind.ROOK, Color.WHITE),
            "a8": Piece(PieceKind.KING, Color.BLACK),
            "e8": Piece(PieceKind.ROOK, Color.BLACK),
        }
    )

    result = match.move(square("e2"), square("f2"))

    assert result is MoveResult.SELF_CHECK
    assert match.board.piece_at(square("e2")) == Piece(PieceKind.ROOK, Color.WHITE)
    assert match.board.piece_at(square("f2")) is None
    assert match.turn is Color.WHITE


@pytest.mark.parametrize(
    ("color", "source", "destination"),
    [
        (Color.WHITE, "b7", "b8"),
        (Color.BLACK, "g2", "g1"),
    ],
)
def test_pawns_promote_to_queens(color: Color, source: str, destination: str) -> None:
    pieces = {
        "h1": Piece(PieceKind.KING, Color.WHITE),
        "a8": Piece(PieceKind.KING, Color.BLACK),
        source: Piece(PieceKind.PAWN, color),
    }
    match = custom_match(pieces, color)

    assert match.move(square(source), square(destination)) is MoveResult.SUCCESS
    assert match.board.piece_at(square(destination)) == Piece(PieceKind.QUEEN, color)


def test_match_board_is_a_defensive_copy() -> None:
    match = Match()
    external_board = match.board

    external_board.place(square("e1"), None)

    assert match.move(square("e2"), square("e4")) is MoveResult.SUCCESS
    assert match.board.find_king(Color.WHITE) == square("e1")
