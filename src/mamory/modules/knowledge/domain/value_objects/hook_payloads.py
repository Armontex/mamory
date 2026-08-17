from dataclasses import dataclass

from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


@dataclass(slots=True, frozen=True)
class UserPromptSubmitPayload:
    prompt: NonEmptyString


@dataclass(slots=True, frozen=True)
class StopPayload:
    last_assistant_message: NonEmptyString


@dataclass(slots=True, frozen=True)
class PreCompactPayload:
    custom_instruction: NonEmptyString | None


@dataclass(slots=True, frozen=True)
class PostCompactPayload:
    compact_summary: NonEmptyString


HookPayload = UserPromptSubmitPayload | StopPayload | PreCompactPayload | PostCompactPayload
