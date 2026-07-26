"""Text presentation for the terminal game."""

from chess_out.board import Board
from chess_out.match import Match
from chess_out.model import Color, MatchStatus, MoveResult, Position

WELCOME = """\
CHESS.out
Two-player terminal chess.
Moves use coordinates, for example e2 e4.
Type help during the game or quit at any prompt.

"""

HELP = """\
Moves: e2 e4 (e2e4 also works)
Commands: help (h or ?), quit (q)
White pieces are uppercase; Black pieces are lowercase.
Pawns promote to queens automatically.
Castling and en passant are not supported.
"""

INVALID_INPUT = "Invalid input. Use e2 e4, help, or quit.\n"

MOVE_ERRORS = {
    MoveResult.GAME_OVER: "The game is already over.\n",
    MoveResult.NO_PIECE: "There is no piece on that square.\n",
    MoveResult.WRONG_SIDE: "That piece belongs to the other side.\n",
    MoveResult.FRIENDLY_DESTINATION: ("That square contains one of your own pieces.\n"),
    MoveResult.SELF_CHECK: "That move would leave your king in check.\n",
}


def render_board(board: Board) -> str:
    lines = ["  +-----------------+"]
    for row in range(8):
        symbols = []
        for column in range(8):
            piece = board.piece_at(Position(row, column))
            symbols.append(piece.symbol if piece is not None else ".")
        lines.append(f"{8 - row} | {' '.join(symbols)} |")
    lines.extend(("  +-----------------+", "    a b c d e f g h"))
    return "\n".join(lines) + "\n"


def render_match(match: Match, white_name: str, black_name: str) -> str:
    heading = f"\n{white_name} (White) vs {black_name} (Black)\n\n"
    return (
        heading
        + render_board(match.board)
        + render_status(match, white_name, black_name)
    )


def render_status(match: Match, white_name: str, black_name: str) -> str:
    current = _player_name(match.turn, white_name, black_name)
    if match.status is MatchStatus.CHECKMATE:
        winner = match.winner
        if winner is None:
            raise ValueError("a checkmate must have a winner")
        return (
            f"Checkmate! {_player_name(winner, white_name, black_name)} "
            f"({winner.value}) wins.\n"
        )
    if match.status is MatchStatus.STALEMATE:
        return "Stalemate. The game is a draw.\n"

    prefix = ""
    if match.status is MatchStatus.CHECK:
        prefix = f"Check! {current} ({match.turn.value}) is in check.\n"
    return prefix + f"Turn: {current} ({match.turn.value})\n"


def move_error(result: MoveResult) -> str:
    return MOVE_ERRORS.get(result, "That move is not legal.\n")


def _player_name(color: Color, white_name: str, black_name: str) -> str:
    return white_name if color is Color.WHITE else black_name
