from enum import StrEnum


class ObservationKind(StrEnum):
    USER_PROMPT = "user_prompt"


class ObservationSource(StrEnum):
    CLAUDE = "claude"
    CODEX = "codex"
