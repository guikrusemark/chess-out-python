from chess_out.board import Board
from chess_out.model import Color, MoveResult, Piece, PieceKind, Position
from chess_out.presenter import HELP, INVALID_INPUT, move_error, render_board


def test_render_initial_board_from_white_perspective() -> None:
    assert (
        render_board(Board())
        == """\
  +-----------------+
8 | r n b q k b n r |
7 | p p p p p p p p |
6 | . . . . . . . . |
5 | . . . . . . . . |
4 | . . . . . . . . |
3 | . . . . . . . . |
2 | P P P P P P P P |
1 | R N B Q K B N R |
  +-----------------+
    a b c d e f g h
"""
    )


def test_help_and_invalid_input_describe_supported_syntax() -> None:
    assert "e2e4 also works" in HELP
    assert "quit (q)" in HELP
    assert "Castling and en passant are not supported." in HELP
    assert INVALID_INPUT == "Invalid input. Use e2 e4, help, or quit.\n"


def test_all_move_errors_have_the_expected_message() -> None:
    assert move_error(MoveResult.NO_PIECE) == ("There is no piece on that square.\n")
    assert move_error(MoveResult.WRONG_SIDE) == (
        "That piece belongs to the other side.\n"
    )
    assert move_error(MoveResult.FRIENDLY_DESTINATION) == (
        "That square contains one of your own pieces.\n"
    )
    assert move_error(MoveResult.SELF_CHECK) == (
        "That move would leave your king in check.\n"
    )
    assert move_error(MoveResult.GAME_OVER) == "The game is already over.\n"
    assert move_error(MoveResult.ILLEGAL_MOVE) == "That move is not legal.\n"


def test_render_board_uses_piece_colors() -> None:
    board = Board.empty()
    board.place(Position.parse("a1"), Piece(PieceKind.QUEEN, Color.WHITE))
    board.place(Position.parse("h8"), Piece(PieceKind.QUEEN, Color.BLACK))

    rendered = render_board(board)

    assert "8 | . . . . . . . q |" in rendered
    assert "1 | Q . . . . . . . |" in rendered
