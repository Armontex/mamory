from collections.abc import Callable
from types import TracebackType
from typing import Self

from sqlalchemy.ext.asyncio import AsyncSession

from mamory.infra.database.repositories.hook_event import HookEventRepository


class UoWNotStartedError(RuntimeError): ...


class UnitOfWork:
    def __init__(
        self,
        session_factory: Callable[[], AsyncSession],
    ) -> None:
        self._session_factory = session_factory
        self._session: AsyncSession | None = None
        self._is_committed: bool = False

    async def __aenter__(self) -> Self:
        self._session = self._session_factory()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ):
        if self._session is None:
            raise UoWNotStartedError()

        try:
            if (exc_type is not None) or (not self._is_committed):
                await self._session.rollback()
        finally:
            await self._session.aclose()
            self._session = None
            self._is_committed = False

    async def rollback(self) -> None:
        if self._session is None:
            raise UoWNotStartedError()

        await self._session.rollback()
        self._is_committed = False

    async def commit(self) -> None:
        if self._session is None:
            raise UoWNotStartedError()

        await self._session.commit()
        self._is_committed = True

    @property
    def hook_event_repo(self) -> HookEventRepository:
        if self._session is None:
            raise UoWNotStartedError()
        return HookEventRepository(self._session)
