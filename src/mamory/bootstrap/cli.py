from typer import Context, Typer, echo

from mamory.config.settings import Settings
from mamory.presentation.cli import typer as base_typer


def create_cli_app(settings: Settings) -> Typer:

    app = Typer(help="Agent memory management CLI.")

    def root(ctx: Context) -> None:
        if ctx.invoked_subcommand is None:
            echo(ctx.get_help())

    def version() -> None:
        echo(settings.version)

    app.callback()(root)
    app.command(name="version")(version)
    app.add_typer(base_typer)

    return app
