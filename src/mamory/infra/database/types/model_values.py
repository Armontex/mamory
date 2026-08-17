from datetime import datetime
from pathlib import Path
from typing import TypedDict
from uuid import UUID

from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource


class HookEventModelValues(TypedDict):
    id: UUID
    source: HookSource
    session_id: UUID
    prompt_id: UUID | None
    transcript_path: Path
    cwd: Path
    hook_event_name: HookEventName
    payload: HookPayloadData
    ingested_at: datetime
    processed_at: datetime | None
