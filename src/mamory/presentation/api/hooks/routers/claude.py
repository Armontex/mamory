from http import HTTPStatus

from fastapi import APIRouter, Response

from mamory.presentation.api.hooks.requests.claude import StopRequest, UserPromptSubmitRequest

router = APIRouter(prefix="/claude")


@router.post(
    path="/user-prompt-submit",
    response_model=None,
    status_code=HTTPStatus.NO_CONTENT,
    response_class=Response,
)
async def user_prompt_submit(
    body: UserPromptSubmitRequest,
) -> Response:
    # Вообще подумать, возможно стоит тут так же подмешивать релевантное что-нибудь
    print(body.model_dump_json(indent=2))
    return Response(status_code=HTTPStatus.NO_CONTENT)


@router.post(
    path="/stop", response_model=None, status_code=HTTPStatus.NO_CONTENT, response_class=Response
)
async def stop(body: StopRequest) -> Response:
    print(body.model_dump_json(indent=2))
    return Response(status_code=HTTPStatus.NO_CONTENT)
