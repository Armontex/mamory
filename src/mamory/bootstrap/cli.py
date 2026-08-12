from typer import Typer

from mamory.config.settings import get_settings
from mamory.observability.logging import setup_logging


def create_app() -> Typer:
    settings = get_settings()
    setup_logging(settings)

    app = Typer(help="Agent memory management CLI.")

    return app
