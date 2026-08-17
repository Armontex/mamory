from dataclasses import dataclass
from pathlib import Path
from uuid import UUID

from mamory.modules.knowledge.domain.enums import HookEventName, HookSource
from mamory.modules.knowledge.domain.value_objects.hook_payloads import HookPayload


@dataclass(slots=True, frozen=True)
class SaveHookEventCommand:
    source: HookSource
    session_id: UUID
    prompt_id: UUID | None
    transcript_path: Path
    cwd: Path
    hook_event_name: HookEventName
    payload: HookPayload
