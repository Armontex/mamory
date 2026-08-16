from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from dishka import AsyncContainer
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from mamory.presentation.api import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    container: AsyncContainer = app.state.container
    try:
        yield
    finally:
        await container.close()


def create_api_app(container: AsyncContainer) -> FastAPI:
    app = FastAPI(
        title="Mamory API",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.state.container = container
    setup_dishka(container=container, app=app)

    app.include_router(api_router)
    return app
