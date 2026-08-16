from typing import Protocol

from mamory.modules.knowledge.domain.entities.hook_event import HookEvent


class HookEventRepository(Protocol):
    async def add_if_absent(self, entity: HookEvent) -> bool: ...
