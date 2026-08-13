from http import HTTPStatus

from fastapi import APIRouter

from mamory.presentation.api.hooks.requests.claude import UserPromptRequest

router = APIRouter(prefix="/claude")


@router.post(
    path="/user-prompt-submit",
    response_model=None,
    status_code=HTTPStatus.CREATED,
)
async def user_prompt_submit(
    body: UserPromptRequest,
) -> None:
    print(body.model_dump_json(indent=2))
