from io import StringIO

from chess_out.cli import run_game


def run_script(script: str) -> str:
    output = StringIO()
    assert run_game(StringIO(script), output) == 0
    return output.getvalue()


def test_help_invalid_input_and_rejected_move_do_not_redraw() -> None:
    output = run_script("Alice\nBob\nhelp\nnot-a-command\ne2 e5\nquit\n")

    assert "Moves: e2 e4 (e2e4 also works)\n" in output
    assert "Invalid input. Use e2 e4, help, or quit.\n" in output
    assert "That move is not legal.\n" in output
    assert output.count("Alice (White) vs Bob (Black)") == 1
    assert output.count("Alice (White)> ") == 4


def test_legal_move_redraws_board_and_switches_prompt() -> None:
    output = run_script("Alice\nBob\ne2 e4\nquit\n")

    assert output.count("Alice (White) vs Bob (Black)") == 2
    assert "4 | . . . . P . . . |" in output
    assert output.endswith("Bob (Black)> Goodbye!\n")


def test_eof_at_move_prompt_is_reported() -> None:
    output = run_script("Alice\nBob\n")

    assert output.endswith("Alice (White)> Input closed. Goodbye!\n")


def test_check_message_precedes_the_next_prompt() -> None:
    output = run_script("Alice\nBob\ne2 e4\nf7 f6\nd1 h5\nquit\n")

    assert "Check! Bob (Black) is in check.\nTurn: Bob (Black)\n" in output
    assert output.endswith("Bob (Black)> Goodbye!\n")


def test_fools_mate_draws_final_board_and_stops() -> None:
    output = run_script("Alice\nBob\nf2 f3\ne7 e5\ng2 g4\nd8 h4\n")

    assert output.count("Alice (White) vs Bob (Black)") == 5
    assert output.endswith("Checkmate! Bob (Black) wins.\n")
    assert "Goodbye!" not in output
    assert output.count("Alice (White)> ") == 2
    assert output.count("Bob (Black)> ") == 2


def test_crlf_and_final_line_without_newline_are_consumed() -> None:
    output = run_script(" Alice \r\n Bob \r\nE2E4\r\nquit")

    assert "Alice (White) vs Bob (Black)" in output
    assert "4 | . . . . P . . . |" in output
    assert output.endswith("Bob (Black)> Goodbye!\n")
