from structlog import get_logger

from mamory.modules.knowledge.application.dto.commands import SaveHookEventCommand
from mamory.modules.knowledge.application.ports.unit_of_work import UoWFactory
from mamory.modules.knowledge.domain.entities.hook_event import HookEvent
from mamory.modules.knowledge.domain.types import Clock, IDGen

logger = get_logger(__name__)


class SaveHookEventUseCase:
    def __init__(
        self,
        *,
        uow_factory: UoWFactory,
        clock: Clock,
        id_gen: IDGen,
    ) -> None:
        self._uow_factory = uow_factory
        self._clock = clock
        self._id_gen = id_gen

    async def execute(self, command: SaveHookEventCommand) -> None:
        hook_event = HookEvent.create(
            source=command.source,
            session_id=command.session_id,
            prompt_id=command.prompt_id,
            transcript_path=command.transcript_path,
            cwd=command.cwd,
            hook_event_name=command.hook_event_name,
            payload=command.payload,
            id_gen=self._id_gen,
            clock=self._clock,
        )

        uow = self._uow_factory()
        async with uow:
            is_added = await uow.hook_event_repo.add_if_absent(hook_event)
            await uow.commit()
        self._log_result(hook_event, is_added)

    @staticmethod
    def _log_result(hook_event: HookEvent, is_added: bool) -> None:
        if is_added:
            logger.info(
                "save_hook_event.successful",
                source=hook_event.source,
                session_id=hook_event.session_id,
                prompt_id=hook_event.prompt_id,
                hook_event_name=hook_event.hook_event_name.value,
            )
        else:
            logger.warning(
                "save_hook_event.duplicate",
                source=hook_event.source,
                session_id=hook_event.session_id,
                prompt_id=hook_event.prompt_id,
                hook_event_name=hook_event.hook_event_name.value,
            )
