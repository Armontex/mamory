from dataclasses import dataclass

from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


@dataclass(frozen=True, slots=True)
class ConversationTurnPayload:
    user_prompt: NonEmptyString
    assistant_response: NonEmptyString


ObservationPayload = ConversationTurnPayload
