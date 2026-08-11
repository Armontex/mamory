from typer import Context, Typer, echo


def create_app() -> Typer:
    app = Typer(help="Agent memory management CLI.", invoke_without_command=True)

    def root(ctx: Context) -> None:
        """Manage observations and learned agent knowledge."""
        if ctx.invoked_subcommand is None:
            echo(ctx.get_help())

    app.callback()(root)

    return app
