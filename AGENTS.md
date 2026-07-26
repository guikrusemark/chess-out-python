# Chess.out Python agent guide

## Goal

Keep this repository a small, readable Python study project.
The application must remain a playable two-player chess game in the terminal.

## Scope

- First-party code lives in `src/chess_out/` and `tests/`.
- Keep the CLI separate from the chess model.
- Keep generated files in tool-specific caches or `dist/`.

## Code

- Support Python 3.11 and newer.
- Use the standard library for runtime behavior.
- Prefer typed values, dataclasses, and enums where they clarify the model.
- Use small functions with names that explain their intent.
- Validate board positions before indexing.
- Keep chess rules in the model, not in the CLI.
- Add comments only when the reason is not clear from the code.
- Do not add abstractions without an immediate use.

## Minimum game

- Accept moves in coordinate notation, for example `e2 e4`.
- Enforce piece movement, blocked paths, captures, and alternating turns.
- Reject moves that leave the moving side in check.
- Detect checkmate and stalemate.
- Promote pawns to queens automatically.
- Support `help` and `quit`.
- Castling and en passant may remain documented limitations.

## Build and tests

Use uv for project commands:

```bash
uv sync
uv run chess-out
uv run pytest
uv run ruff format --check .
uv run ruff check .
```

- Add or update tests with every rule change.
- Run focused tests first, then the full suite.
- Keep Ruff formatting and lint checks clean.
- Keep commands portable across Windows and Linux.

## Commits

- Keep each commit focused and reversible.
- Keep each commit between 50 and 150 changed lines.
- Measure staged additions plus deletions before committing.
- Do not push until tests and final review pass.
- Update documentation when behavior or commands change.

## Documentation

Keep `README.md` short and truthful. It must explain:

- what currently works;
- required tools;
- how to install, test, and run;
- move syntax and supported commands;
- intentionally unsupported chess rules.
