# Chess.out Python

[Repository](https://github.com/guikrusemark/chess-out-python)  [v0.1.1](https://github.com/guikrusemark/chess-out-python/tree/v0.1.1) — Version lookup before starting a game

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

## Versioning

Run `uv run chess-out --version` to print the installed version and exit
before either player is prompted. The command reads the metadata of the
`chess-out-python` distribution.

For a release, change `project.version` in `pyproject.toml`, run `uv lock`,
then run `uv run pytest tests/test_version.py` to check the installation.

- `X.0.0` marks a major release, such as the first stable game.
- `x.Y.0` adds a feature, such as castling.
- `x.y.Z` covers fixes, polish and compatible additions, such as clearer
  move errors or the new `--version` option in 0.1.1.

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
