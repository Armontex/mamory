from pathlib import Path
from uuid import UUID

from pydantic import Field, field_validator

from mamory.presentation.api.base import BaseRequest


class _Envelope(BaseRequest):
    session_id: UUID
    prompt_id: UUID
    transcript_path: Path
    cwd: Path


class _PromptEnvelope(_Envelope):
    prompt_id: UUID


class UserPromptSubmitRequest(_PromptEnvelope):
    prompt: str = Field(min_length=1)


class StopRequest(_PromptEnvelope):
    last_assistant_message: str = Field(min_length=1)


class PreCompactRequest(_Envelope):
    custom_instructions: str | None = Field(default=None, min_length=1)

    @field_validator("custom_instructions", mode="after")
    @classmethod
    def _validate_empty_string(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            return None
        return value


class PostCompactRequest(_Envelope):
    compact_summary: str = Field(min_length=1)
