from dishka import Provider, Scope, provide  # pyright: ignore[reportUnknownVariableType]

from mamory.modules.knowledge.application.ports.unit_of_work import UoWFactory
from mamory.modules.knowledge.application.use_cases.hook_event.save_hook_event import (
    SaveHookEventUseCase,
)
from mamory.modules.knowledge.domain.types import Clock, IDGen


class KnowledgeProvider(Provider):
    scope = Scope.APP

    @provide
    def save_hook_event_uc(
        self,
        uow_factory: UoWFactory,
        clock: Clock,
        id_gen: IDGen,
    ) -> SaveHookEventUseCase:
        return SaveHookEventUseCase(
            uow_factory=uow_factory,
            clock=clock,
            id_gen=id_gen,
        )
