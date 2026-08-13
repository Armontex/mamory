from typer import Typer

from .commands import typer as commands_typer

typer = Typer()

typer.add_typer(commands_typer)
