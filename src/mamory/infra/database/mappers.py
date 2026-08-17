from mamory.infra.database.exceptions import PersistenceMappingError
from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    HookPayload,
    StopPayload,
    UserPromptSubmitPayload,
)
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


def payload_to_data(payload: HookPayload) -> HookPayloadData:
    if isinstance(payload, UserPromptSubmitPayload):
        return {"prompt": str(payload.prompt)}

    if isinstance(payload, StopPayload):  # pyright: ignore[reportUnnecessaryIsInstance]
        return {
            "last_assistant_message": str(
                payload.last_assistant_message,
            ),
        }

    raise NotImplementedError(f"Unsupported payload type {type(payload)}")


def payload_to_domain(
    event_name: HookEventName,
    payload: HookPayloadData,
) -> HookPayload:
    match event_name:
        case HookEventName.USER_PROMPT_SUBMIT:
            prompt = payload.get("prompt")
            if not isinstance(prompt, str):
                raise PersistenceMappingError("Invalid UserPromptSubmit payload")

            return UserPromptSubmitPayload(
                prompt=NonEmptyString(prompt),
            )

        case HookEventName.STOP:
            message = payload.get("last_assistant_message")
            if not isinstance(message, str):
                raise PersistenceMappingError("Invalid Stop payload")

            return StopPayload(
                last_assistant_message=NonEmptyString(message),
            )
