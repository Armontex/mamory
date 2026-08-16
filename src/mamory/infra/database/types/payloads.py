from typing import TypedDict


class UserPromptSubmitPayloadData(TypedDict):
    prompt: str


class StopPayloadData(TypedDict):
    last_assistant_message: str


HookPayloadData = UserPromptSubmitPayloadData | StopPayloadData
