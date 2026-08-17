from collections.abc import Mapping
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from types import MappingProxyType
from uuid import UUID

from mamory.modules.knowledge.domain.enums import HookEventName, HookSource
from mamory.modules.knowledge.domain.exceptions import InvariantViolation
from mamory.modules.knowledge.domain.types import Clock, IDGen
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    HookPayload,
    PostCompactPayload,
    PreCompactPayload,
    StopPayload,
    UserPromptSubmitPayload,
)

_HOOK_EVENT_NAME_PAYLOAD: Mapping[HookEventName, type[HookPayload]] = MappingProxyType(
    {
        HookEventName.USER_PROMPT_SUBMIT: UserPromptSubmitPayload,
        HookEventName.STOP: StopPayload,
        HookEventName.PRE_COMPACT: PreCompactPayload,
        HookEventName.POST_COMPACT: PostCompactPayload,
    }
)

_PROMPT_SCOPED_HOOK_EVENT_NAMES = frozenset(
    {
        HookEventName.USER_PROMPT_SUBMIT,
        HookEventName.STOP,
    }
)


@dataclass(frozen=True, slots=True)
class HookEvent:
    id: UUID
    source: HookSource
    session_id: UUID
    prompt_id: UUID | None
    transcript_path: Path
    cwd: Path
    hook_event_name: HookEventName
    payload: HookPayload
    ingested_at: datetime
    processed_at: datetime | None

    def __post_init__(self) -> None:
        self._check_hook_event_name_payload()
        self._check_prompt_id()

        if self.processed_at and (self.processed_at < self.ingested_at):
            raise InvariantViolation("processed_at cannot be earlier than ingested_at")

    @classmethod
    def create(
        cls,
        *,
        source: HookSource,
        session_id: UUID,
        prompt_id: UUID | None,
        transcript_path: Path,
        cwd: Path,
        hook_event_name: HookEventName,
        payload: HookPayload,
        id_gen: IDGen,
        clock: Clock,
    ) -> HookEvent:
        return HookEvent(
            id=id_gen(),
            source=source,
            session_id=session_id,
            prompt_id=prompt_id,
            transcript_path=transcript_path,
            cwd=cwd,
            hook_event_name=hook_event_name,
            payload=payload,
            ingested_at=clock(),
            processed_at=None,
        )

    def mark_processed(self, *, processed_at: datetime) -> HookEvent:
        return replace(
            self,
            processed_at=processed_at,
        )

    def is_related_to(self, other: HookEvent) -> bool:
        return (
            self.source == other.source
            and self.session_id == other.session_id
            and self.prompt_id == other.prompt_id
        )

    def _check_hook_event_name_payload(self) -> None:
        expected_type = _HOOK_EVENT_NAME_PAYLOAD[self.hook_event_name]
        if not isinstance(self.payload, expected_type):
            raise InvariantViolation(
                f"Invalid type Payload. Expected {expected_type}, received {type(self.payload)}"
            )

    def _check_prompt_id(self) -> None:
        if self.hook_event_name in _PROMPT_SCOPED_HOOK_EVENT_NAMES and self.prompt_id is None:
            raise InvariantViolation(f"{self.hook_event_name} requires prompt_id")

    def __repr__(self) -> str:
        return (
            f"HookEvent(hook_event_name={self.hook_event_name}, source={self.source},"
            f" session_id={self.session_id}, prompt_id={self.prompt_id})"
        )
