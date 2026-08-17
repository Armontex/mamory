from pathlib import Path
from uuid import UUID

from pydantic import Field, field_validator

from mamory.presentation.api.base import BaseRequest


class _ClaudeEnvelope(BaseRequest):
    session_id: UUID
    transcript_path: Path
    cwd: Path


class _ClaudePromptEnvelope(_ClaudeEnvelope):
    prompt_id: UUID


class ClaudeUserPromptSubmitRequest(_ClaudePromptEnvelope):
    prompt: str = Field(min_length=1)


class ClaudeStopRequest(_ClaudePromptEnvelope):
    last_assistant_message: str = Field(min_length=1)


class ClaudePreCompactRequest(_ClaudeEnvelope):
    custom_instructions: str | None = Field(default=None, min_length=1)

    @field_validator("custom_instructions", mode="after")
    @classmethod
    def _validate_empty_string(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            return None
        return value


class ClaudePostCompactRequest(_ClaudeEnvelope):
    compact_summary: str = Field(min_length=1)
