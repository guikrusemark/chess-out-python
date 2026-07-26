from io import StringIO

from chess_out.cli import run_game
from chess_out.presenter import WELCOME


def run_script(script: str) -> str:
    output = StringIO()
    assert run_game(StringIO(script), output) == 0
    return output.getvalue()


def test_immediate_eof_has_exact_transcript() -> None:
    assert run_script("") == (
        WELCOME + "White player name (or quit): " + "Input closed. Goodbye!\n"
    )


def test_quit_works_at_either_name_prompt() -> None:
    assert run_script("quit\n").endswith("White player name (or quit): Goodbye!\n")
    assert run_script("Alice\nQUIT\n").endswith(
        "Black player name (or quit): Goodbye!\n"
    )


def test_names_are_trimmed_and_q_is_a_valid_name() -> None:
    output = run_script("  Alice Smith  \nq\nquit\n")

    assert "Alice Smith (White) vs q (Black)" in output
    assert output.endswith("Alice Smith (White)> Goodbye!\n")


def test_blank_and_control_names_are_rejected() -> None:
    output = run_script("\nAl\x07ice\nAlice\nBob\nquit\n")

    assert "Name cannot be empty.\n" in output
    assert "Name cannot contain control characters.\n" in output
    assert output.count("White player name (or quit): ") == 3


def test_eof_at_black_name_prompt_is_reported() -> None:
    output = run_script("Alice")

    assert output.endswith("Black player name (or quit): Input closed. Goodbye!\n")
