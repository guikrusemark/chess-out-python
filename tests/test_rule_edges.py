from chess_out.board import Board
from chess_out.match import Match
from chess_out.model import Color, MoveResult, Piece, PieceKind, Position


def square(notation: str) -> Position:
    return Position.parse(notation)


def custom_match(pieces: dict[str, Piece]) -> Match:
    board = Board.empty()
    for notation, piece in pieces.items():
        board.place(square(notation), piece)
    return Match(board)


def test_capture_replaces_the_enemy_piece() -> None:
    match = Match()
    for source, destination in [
        ("e2", "e4"),
        ("d7", "d5"),
        ("e4", "d5"),
    ]:
        assert match.move(square(source), square(destination)) is MoveResult.SUCCESS

    assert match.board.piece_at(square("e4")) is None
    assert match.board.piece_at(square("d5")) == Piece(PieceKind.PAWN, Color.WHITE)


def test_self_checking_capture_restores_both_pieces() -> None:
    black_pawn = Piece(PieceKind.PAWN, Color.BLACK)
    match = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "e2": Piece(PieceKind.ROOK, Color.WHITE),
            "a8": Piece(PieceKind.KING, Color.BLACK),
            "e8": Piece(PieceKind.ROOK, Color.BLACK),
            "f2": black_pawn,
        }
    )

    assert match.move(square("e2"), square("f2")) is MoveResult.SELF_CHECK
    assert match.board.piece_at(square("e2")) == Piece(PieceKind.ROOK, Color.WHITE)
    assert match.board.piece_at(square("f2")) == black_pawn


def test_kings_cannot_become_adjacent() -> None:
    match = custom_match(
        {
            "e1": Piece(PieceKind.KING, Color.WHITE),
            "e3": Piece(PieceKind.KING, Color.BLACK),
        }
    )

    assert match.move(square("e1"), square("e2")) is MoveResult.SELF_CHECK


def test_friendly_occupied_square_is_defended() -> None:
    match = custom_match(
        {
            "b4": Piece(PieceKind.KING, Color.WHITE),
            "h8": Piece(PieceKind.KING, Color.BLACK),
            "b5": Piece(PieceKind.PAWN, Color.BLACK),
            "c5": Piece(PieceKind.ROOK, Color.BLACK),
        }
    )

    assert match.move(square("b4"), square("b5")) is MoveResult.SELF_CHECK


def test_pinned_piece_still_contributes_to_attack_map() -> None:
    match = custom_match(
        {
            "b4": Piece(PieceKind.KING, Color.WHITE),
            "c1": Piece(PieceKind.ROOK, Color.WHITE),
            "c5": Piece(PieceKind.ROOK, Color.BLACK),
            "c8": Piece(PieceKind.KING, Color.BLACK),
        }
    )

    assert match.move(square("b4"), square("b5")) is MoveResult.SELF_CHECK


def test_capture_promotion_creates_a_same_color_queen() -> None:
    match = custom_match(
        {
            "h1": Piece(PieceKind.KING, Color.WHITE),
            "b7": Piece(PieceKind.PAWN, Color.WHITE),
            "a8": Piece(PieceKind.ROOK, Color.BLACK),
            "h8": Piece(PieceKind.KING, Color.BLACK),
        }
    )

    assert match.move(square("b7"), square("a8")) is MoveResult.SUCCESS
    assert match.board.piece_at(square("a8")) == Piece(PieceKind.QUEEN, Color.WHITE)
