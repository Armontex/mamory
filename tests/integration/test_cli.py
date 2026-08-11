from typer.testing import CliRunner

from mamory import main


def test_cli_displays_help() -> None:
    result = CliRunner().invoke(main, ["--help"])

    assert result.exit_code == 0
    assert "Usage:" in result.stdout


def test_cli_without_arguments_displays_help() -> None:
    result = CliRunner().invoke(main)

    assert result.exit_code == 0
    assert "Usage:" in result.stdout
