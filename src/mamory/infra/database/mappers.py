from mamory.infra.database.exceptions import PersistenceMappingError
from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    HookPayload,
    PostCompactPayload,
    PreCompactPayload,
    StopPayload,
    UserPromptSubmitPayload,
)
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString

_MISSING = object()


def payload_to_data(payload: HookPayload) -> HookPayloadData:
    if isinstance(payload, UserPromptSubmitPayload):
        return {"prompt": str(payload.prompt)}

    if isinstance(payload, StopPayload):
        return {
            "last_assistant_message": str(
                payload.last_assistant_message,
            ),
        }

    if isinstance(payload, PreCompactPayload):
        return {
            "custom_instruction": str(payload.custom_instruction)
            if payload.custom_instruction
            else None
        }

    if isinstance(payload, PostCompactPayload):  # pyright: ignore[reportUnnecessaryIsInstance]
        return {"compact_summary": str(payload.compact_summary)}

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

        case HookEventName.PRE_COMPACT:
            instructions: object = payload.get("custom_instruction", _MISSING)
            if instructions is _MISSING or (
                instructions is not None and not isinstance(instructions, str)
            ):
                raise PersistenceMappingError("Invalid PreCompact payload")

            return PreCompactPayload(
                custom_instruction=NonEmptyString(instructions)
                if instructions is not None
                else None
            )

        case HookEventName.POST_COMPACT:
            summary = payload.get("compact_summary")
            if not isinstance(summary, str):
                raise PersistenceMappingError("Invalid PostCompact payload")

            return PostCompactPayload(compact_summary=NonEmptyString(summary))

        case _:
            raise NotImplementedError(f"Unsupported hook_event_name: {event_name}")
