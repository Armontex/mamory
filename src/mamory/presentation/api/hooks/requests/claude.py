from enum import Enum
from pathlib import Path
from uuid import UUID

from pydantic import Field

from mamory.presentation.api.base import BaseRequest


class HookEvent(Enum):
    USER_PROMPT_SUBMIT = "UserPromptSubmit"


class _Envelope(BaseRequest):
    session_id: str = Field(min_length=1)
    prompt_id: UUID
    transcript_path: Path
    cwd: Path
    hook_event_name: HookEvent


class UserPromptRequest(_Envelope):
    prompt: str = Field(min_length=1)
