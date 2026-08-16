from collections.abc import AsyncGenerator

from dishka import Provider, Scope, provide  # pyright: ignore[reportUnknownVariableType]
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from mamory.config.settings import Settings
from mamory.infra.database.connection import create_engine, create_session_factory
from mamory.infra.database.unit_of_work import UnitOfWork
from mamory.modules.knowledge.application.ports.unit_of_work import UoWFactory


class DatabaseProvider(Provider):
    scope = Scope.APP

    @provide
    async def engine(self, settings: Settings) -> AsyncGenerator[AsyncEngine]:
        engine = create_engine(
            path=settings.db.path,
            echo=settings.db.echo,
        )
        try:
            yield engine
        finally:
            await engine.dispose()

    @provide
    def session_factory(self, engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
        return create_session_factory(engine)

    @provide
    def unit_of_work_factory(
        self,
        session_factory: async_sessionmaker[AsyncSession],
    ) -> UoWFactory:
        def get_uow() -> UnitOfWork:
            return UnitOfWork(session_factory)

        return get_uow
