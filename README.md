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

Enter `help` to show the available commands or `quit` to leave the game.

The game enforces piece movement, blocked paths, captures, alternating turns,
check, checkmate, stalemate, and automatic pawn promotion to a queen.

Castling and en passant are intentionally unsupported.
