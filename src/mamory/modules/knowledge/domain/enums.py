from enum import StrEnum


class HookEventName(StrEnum):
    USER_PROMPT_SUBMIT = "UserPromptSubmit"
    STOP = "Stop"


class ObservationKind(StrEnum):
    USER_PROMPT = "user_prompt"


class HookSource(StrEnum):
    CLAUDE = "claude"
    CODEX = "codex"
