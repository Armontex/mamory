from mamory.bootstrap.cli import create_cli_app
from mamory.config.settings import get_settings
from mamory.observability.logging import setup_logging


def main() -> None:
    settings = get_settings()
    setup_logging(settings)

    cli = create_cli_app(settings)
    cli(obj=settings)
