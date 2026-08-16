from datetime import datetime
from pathlib import Path
from typing import Required, TypedDict
from uuid import UUID

from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource


class HookEventModelValues(TypedDict):
    source: Required[HookSource]
    session_id: Required[UUID]
    prompt_id: Required[UUID]
    transcript_path: Required[Path]
    cwd: Required[Path]
    hook_event_name: Required[HookEventName]
    payload: Required[HookPayloadData]
    ingested_at: Required[datetime]
    processed_at: Required[datetime | None]
