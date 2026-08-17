from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import cast
from uuid import UUID

from mamory.modules.knowledge.domain.entities.hook_event import HookEvent
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource, ObservationKind
from mamory.modules.knowledge.domain.exceptions import InvalidHookEventGroup
from mamory.modules.knowledge.domain.types import Clock, IDGen
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    StopPayload,
    UserPromptSubmitPayload,
)
from mamory.modules.knowledge.domain.value_objects.observation_payloads import (
    ConversationTurnPayload,
    ObservationPayload,
)


@dataclass(frozen=True, slots=True)
class Observation:
    id: UUID
    kind: ObservationKind
    cwd: Path
    source: HookSource
    session_id: UUID
    prompt_id: UUID
    payload: ObservationPayload
    observed_at: datetime
    created_at: datetime

    # Методы создания: из 2х хуков: UserPromptSubmit + Stop к примеру
    @classmethod
    def create_conversation_turn(
        cls,
        *,
        user_prompt_event: HookEvent,
        answer_event: HookEvent,
        id_gen: IDGen,
        clock: Clock,
    ) -> Observation:
        if not user_prompt_event.is_related_to(answer_event):
            raise InvalidHookEventGroup(f"{user_prompt_event!r} is not related to {answer_event!r}")

        if (
            user_prompt_event.hook_event_name is not HookEventName.USER_PROMPT_SUBMIT
            or answer_event.hook_event_name is not HookEventName.STOP
        ):
            raise InvalidHookEventGroup(
                f"expected: {HookEventName.USER_PROMPT_SUBMIT.value} and {HookEventName.STOP}, "
                f"received: {user_prompt_event.hook_event_name.value}"
                f"and {answer_event.hook_event_name.value}"
            )

        user_prompt_payload = cast(UserPromptSubmitPayload, user_prompt_event.payload)
        answer_event_payload = cast(StopPayload, answer_event.payload)
        prompt_id = user_prompt_event.prompt_id
        if prompt_id is None:
            raise InvalidHookEventGroup("UserPromptSubmit must have prompt_id")

        return Observation(
            id=id_gen(),
            kind=ObservationKind.CONVERSATION_TURN,
            cwd=user_prompt_event.cwd,
            source=user_prompt_event.source,
            session_id=user_prompt_event.session_id,
            prompt_id=prompt_id,
            payload=ConversationTurnPayload(
                user_prompt=user_prompt_payload.prompt,
                assistant_response=answer_event_payload.last_assistant_message,
            ),
            observed_at=answer_event.ingested_at,
            created_at=clock(),
        )
