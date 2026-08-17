from typing import Annotated, cast

import uvicorn
from typer import Context, Option, Typer

from mamory.bootstrap.api import create_api_app
from mamory.config.settings import Settings
from mamory.ioc.container import make_app_container
from mamory.utils.api_runtime import API_HOST, publish_api_base_url, remove_api_base_url

typer = Typer()


@typer.command()
def run(
    ctx: Context,
    port: Annotated[int, Option()] = 8421,
) -> None:
    settings = cast(Settings, ctx.obj)
    container = make_app_container(settings)

    api = create_api_app(container)
    runtime_file = publish_api_base_url(port)
    try:
        uvicorn.run(
            app=api,
            host=API_HOST,
            port=port,
            access_log=False,
            log_config=None,
        )
    finally:
        remove_api_base_url(runtime_file)
