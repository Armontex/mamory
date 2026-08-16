from pathlib import Path
from uuid import UUID

from pydantic import Field

from mamory.presentation.api.base import BaseRequest


class _Envelope(BaseRequest):
    session_id: UUID
    prompt_id: UUID
    transcript_path: Path
    cwd: Path


class UserPromptSubmitRequest(_Envelope):
    prompt: str = Field(min_length=1)


class StopRequest(_Envelope):
    last_assistant_message: str = Field(min_length=1)
