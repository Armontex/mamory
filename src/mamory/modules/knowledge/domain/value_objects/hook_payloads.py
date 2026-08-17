from dataclasses import dataclass

from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


@dataclass(slots=True, frozen=True)
class UserPromptSubmitPayload:
    prompt: NonEmptyString


@dataclass(slots=True, frozen=True)
class StopPayload:
    last_assistant_message: NonEmptyString


HookPayload = UserPromptSubmitPayload | StopPayload
