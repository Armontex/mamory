from pathlib import Path
from uuid import UUID

from pydantic import Field

from mamory.presentation.api.base import BaseRequest


class _CodexEnvelope(BaseRequest):
    session_id: UUID
    transcript_path: Path
    cwd: Path


class _CodexTurnEnvelope(_CodexEnvelope):
    turn_id: UUID


class CodexUserPromptSubmitRequest(_CodexTurnEnvelope):
    prompt: str = Field(min_length=1)


class CodexStopRequest(_CodexTurnEnvelope):
    stop_hook_active: bool  # признак того, что текущий turn уже был продолжен через Stop hook.
    last_assistant_message: str = Field(min_length=1)
