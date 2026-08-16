from collections.abc import Callable
from types import TracebackType
from typing import Protocol, Self

from mamory.modules.knowledge.application.ports.repos import HookEventRepository


class IUnitOfWork(Protocol):
    @property
    def hook_event_repo(self) -> HookEventRepository: ...

    async def __aenter__(self) -> Self: ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None: ...

    async def commit(self) -> None: ...
    async def rollback(self) -> None: ...


UoWFactory = Callable[[], IUnitOfWork]
