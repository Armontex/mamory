from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from uuid import UUID

from mamory.modules.knowledge.domain.enums import HookEventName, HookSource
from mamory.modules.knowledge.domain.exceptions import InvariantViolation
from mamory.modules.knowledge.domain.types import Clock
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    HookPayload,
    StopPayload,
    UserPromptSubmitPayload,
)

_HOOK_EVENT_NAME_PAYLOAD: dict[HookEventName, type[HookPayload]] = {
    HookEventName.USER_PROMPT_SUBMIT: UserPromptSubmitPayload,
    HookEventName.STOP: StopPayload,
}


@dataclass(frozen=True, slots=True)
class HookEvent:
    source: HookSource
    session_id: UUID
    prompt_id: UUID
    transcript_path: Path
    cwd: Path
    hook_event_name: HookEventName
    payload: HookPayload
    ingested_at: datetime
    processed_at: datetime | None

    def __post_init__(self) -> None:
        self._check_hook_event_name_payload()

        if self.processed_at and (self.processed_at < self.ingested_at):
            raise InvariantViolation("processed_at cannot be earlier than ingested_at")

    @classmethod
    def create(
        cls,
        *,
        source: HookSource,
        session_id: UUID,
        prompt_id: UUID,
        transcript_path: Path,
        cwd: Path,
        hook_event_name: HookEventName,
        payload: HookPayload,
        clock: Clock,
    ) -> HookEvent:
        return HookEvent(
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

    def __repr__(self) -> str:
        return (
            f"HookEvent(hook_event_name={self.hook_event_name}, source={self.source},"
            f" session_id={self.session_id}, prompt_id={self.prompt_id})"
        )
