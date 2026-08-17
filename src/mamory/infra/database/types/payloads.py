from typing import TypedDict


class UserPromptSubmitPayloadData(TypedDict):
    prompt: str


class StopPayloadData(TypedDict):
    last_assistant_message: str


class PreCompactPayloadData(TypedDict):
    custom_instruction: str | None


class PostCompactPayloadData(TypedDict):
    compact_summary: str


HookPayloadData = (
    UserPromptSubmitPayloadData | StopPayloadData | PreCompactPayloadData | PostCompactPayloadData
)
