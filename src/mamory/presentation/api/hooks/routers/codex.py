from http import HTTPStatus

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Response

from mamory.modules.knowledge.application.dto.commands import SaveHookEventCommand
from mamory.modules.knowledge.application.use_cases.hook_event.save_hook_event import (
    SaveHookEventUseCase,
)
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    StopPayload,
    UserPromptSubmitPayload,
)
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString
from mamory.presentation.api.hooks.requests.codex import (
    CodexStopRequest,
    CodexUserPromptSubmitRequest,
)

router = APIRouter(
    prefix="/codex",
    route_class=DishkaRoute,
)


@router.post(
    path="/user-prompt-submit",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def user_prompt_submit(
    body: CodexUserPromptSubmitRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CODEX,
        session_id=body.session_id,
        prompt_id=body.turn_id,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.USER_PROMPT_SUBMIT,
        payload=UserPromptSubmitPayload(prompt=NonEmptyString(body.prompt)),
    )
    await use_case.execute(command)
    return Response(status_code=HTTPStatus.NO_CONTENT)


@router.post(
    path="/stop",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def stop(
    body: CodexStopRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CODEX,
        session_id=body.session_id,
        prompt_id=body.turn_id,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.STOP,
        payload=StopPayload(
            last_assistant_message=NonEmptyString(body.last_assistant_message),
        ),
    )
    await use_case.execute(command)
    return Response(status_code=HTTPStatus.NO_CONTENT)
