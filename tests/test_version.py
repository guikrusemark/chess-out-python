import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

from chess_out.cli import main


def project_version() -> str:
    project_file = Path(__file__).parents[1] / "pyproject.toml"
    with project_file.open("rb") as source:
        return tomllib.load(source)["project"]["version"]


def test_version_exits_before_player_prompts(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main(("--version",)) == 0

    captured = capsys.readouterr()
    assert captured.out == f"chess-out {project_version()}\n"
    assert captured.err == ""


def test_installed_module_version(tmp_path: Path) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "chess_out.cli", "--version"],
        cwd=tmp_path,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == f"chess-out {project_version()}\n"
    assert result.stderr == ""
