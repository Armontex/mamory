from typing import Annotated, cast

import uvicorn
from typer import Context, Option, Typer

from mamory.bootstrap.api import create_api_app
from mamory.config.settings import Settings
from mamory.ioc.container import make_app_container

typer = Typer()


@typer.command()
def run(
    ctx: Context,
    host: Annotated[str, Option()] = "127.0.0.1",
    port: Annotated[int, Option()] = 8421,
) -> None:
    settings = cast(Settings, ctx.obj)
    container = make_app_container(settings)

    api = create_api_app(container)
    uvicorn.run(
        app=api,
        host=host,
        port=port,
        access_log=False,
        log_config=None,
    )
