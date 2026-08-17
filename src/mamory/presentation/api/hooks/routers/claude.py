from http import HTTPStatus

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Response

from mamory.modules.knowledge.application.dto.commands import SaveHookEventCommand
from mamory.modules.knowledge.application.use_cases.hook_event.save_hook_event import (
    SaveHookEventUseCase,
)
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource
from mamory.modules.knowledge.domain.value_objects.hook_payloads import (
    PostCompactPayload,
    PreCompactPayload,
    StopPayload,
    UserPromptSubmitPayload,
)
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString
from mamory.presentation.api.hooks.requests.claude import (
    ClaudePostCompactRequest,
    ClaudePreCompactRequest,
    ClaudeStopRequest,
    ClaudeUserPromptSubmitRequest,
)

router = APIRouter(
    prefix="/claude",
    route_class=DishkaRoute,
)


@router.post(
    path="/user-prompt-submit",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def user_prompt_submit(
    body: ClaudeUserPromptSubmitRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CLAUDE,
        session_id=body.session_id,
        prompt_id=body.prompt_id,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.USER_PROMPT_SUBMIT,
        payload=UserPromptSubmitPayload(prompt=NonEmptyString(body.prompt)),
    )
    await use_case.execute(command)
    return Response(status_code=HTTPStatus.NO_CONTENT)  # TODO: Возвращать релевантные воспоминания


@router.post(
    path="/stop",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def stop(
    body: ClaudeStopRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CLAUDE,
        session_id=body.session_id,
        prompt_id=body.prompt_id,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.STOP,
        payload=StopPayload(
            last_assistant_message=NonEmptyString(body.last_assistant_message),
        ),
    )
    await use_case.execute(command)
    return Response(status_code=HTTPStatus.NO_CONTENT)


@router.post(
    path="/pre-compact",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def pre_compact(
    body: ClaudePreCompactRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CLAUDE,
        session_id=body.session_id,
        prompt_id=None,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.PRE_COMPACT,
        payload=PreCompactPayload(
            custom_instruction=NonEmptyString(body.custom_instructions)
            if body.custom_instructions is not None
            else None,
        ),
    )
    await use_case.execute(command)
    # TODO: Возвращать релевантные воспоминания для compact (типа на чём сакцентировать внимание,
    # ВОЗМОЖНО !!! Решение не принято, ибо может испортить)
    return Response(status_code=HTTPStatus.NO_CONTENT)


@router.post(
    path="/post-compact",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def post_compact(
    body: ClaudePostCompactRequest,
    use_case: FromDishka[SaveHookEventUseCase],
) -> Response:
    command = SaveHookEventCommand(
        source=HookSource.CLAUDE,
        session_id=body.session_id,
        prompt_id=None,
        transcript_path=body.transcript_path,
        cwd=body.cwd,
        hook_event_name=HookEventName.POST_COMPACT,
        payload=PostCompactPayload(compact_summary=NonEmptyString(body.compact_summary)),
    )
    await use_case.execute(command)
    # TODO: Возвращать релевантные воспоминания (focus, session) возможно
    return Response(status_code=HTTPStatus.NO_CONTENT)
