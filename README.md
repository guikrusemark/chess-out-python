# Chess.out Python

A small two-player chess game for the terminal, rewritten in Python.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)

## Setup and commands

```bash
uv sync
uv run chess-out
uv run pytest
uv run ruff format --check .
uv run ruff check .
```

The same commands work in Windows PowerShell and Linux shells after uv is
installed.

## Playing

Enter a move as two board coordinates separated by whitespace:

```text
e2 e4
```

Moves can also be written without the space, as in `e2e4`. Coordinates are
case-insensitive. Enter `help`, `h`, or `?` to show help; enter `quit` or `q`
to leave the game.

The game enforces piece movement, blocked paths, captures, alternating turns,
check, checkmate, stalemate, and automatic pawn promotion to a queen.

The scope intentionally matches the original study project. It does not
support:

- castling;
- en passant;
- repetition draws;
- the fifty-move rule;
- insufficient-material detection;
- promotion choices other than a queen.
