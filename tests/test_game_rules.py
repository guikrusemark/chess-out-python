from chess_out.board import Board
from chess_out.match import Match
from chess_out.model import (
    Color,
    MatchStatus,
    MoveResult,
    Piece,
    PieceKind,
    Position,
)


def square(notation: str) -> Position:
    return Position.parse(notation)


def custom_match(pieces: dict[str, Piece], turn: Color = Color.WHITE) -> Match:
    board = Board.empty()
    for notation, piece in pieces.items():
        board.place(square(notation), piece)
    return Match(board, turn)


def test_fools_mate_reports_black_as_winner() -> None:
    match = Match()
    for source, destination in [
        ("f2", "f3"),
        ("e7", "e5"),
        ("g2", "g4"),
        ("d8", "h4"),
    ]:
        assert match.move(square(source), square(destination)) is MoveResult.SUCCESS

    assert match.status is MatchStatus.CHECKMATE
    assert match.winner is Color.BLACK
    assert match.move(square("e2"), square("e3")) is MoveResult.GAME_OVER


def test_side_in_check_must_answer_the_threat() -> None:
    match = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "a1": Piece(PieceKind.ROOK, Color.WHITE),
            "a8": Piece(PieceKind.KING, Color.BLACK),
            "e8": Piece(PieceKind.ROOK, Color.BLACK),
        }
    )

    assert match.status is MatchStatus.CHECK
    assert match.move(square("a1"), square("a2")) is MoveResult.SELF_CHECK
    assert match.move(square("e1"), square("d1")) is MoveResult.SUCCESS


def test_king_cannot_move_into_a_pawn_attack() -> None:
    match = custom_match(
        {
            "e4": Piece(PieceKind.KING, Color.WHITE),
            "a8": Piece(PieceKind.KING, Color.BLACK),
            "d6": Piece(PieceKind.PAWN, Color.BLACK),
        }
    )

    assert match.move(square("e4"), square("e5")) is MoveResult.SELF_CHECK


def test_move_can_create_stalemate() -> None:
    match = custom_match(
        {
            "c6": Piece(PieceKind.KING, Color.WHITE),
            "c7": Piece(PieceKind.QUEEN, Color.WHITE),
            "a8": Piece(PieceKind.KING, Color.BLACK),
        }
    )

    assert match.move(square("c7"), square("b6")) is MoveResult.SUCCESS
    assert match.status is MatchStatus.STALEMATE


def test_promotion_happens_before_status_calculation() -> None:
    match = custom_match(
        {
            "h1": Piece(PieceKind.KING, Color.WHITE),
            "b7": Piece(PieceKind.PAWN, Color.WHITE),
            "a7": Piece(PieceKind.KING, Color.BLACK),
        }
    )

    assert match.move(square("b7"), square("b8")) is MoveResult.SUCCESS
    assert match.status is MatchStatus.CHECK


def test_castling_and_en_passant_are_not_supported() -> None:
    castling = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "h1": Piece(PieceKind.ROOK, Color.WHITE),
            "e8": Piece(PieceKind.KING, Color.BLACK),
        }
    )
    assert castling.move(square("e1"), square("g1")) is MoveResult.ILLEGAL_MOVE

    match = Match()
    for source, destination in [
        ("e2", "e4"),
        ("a7", "a6"),
        ("e4", "e5"),
        ("d7", "d5"),
    ]:
        assert match.move(square(source), square(destination)) is MoveResult.SUCCESS
    assert match.move(square("e5"), square("d6")) is MoveResult.ILLEGAL_MOVE
