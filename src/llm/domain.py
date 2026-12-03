from enum import StrEnum
from typing import NotRequired, TypedDict


class MessageRole(StrEnum):
    HUMAN = 'human'
    ASSISTANT = 'assistant'
    SYSTEM = 'system'
    TOOL = 'tool'


class ToolCall(TypedDict):
    id: str
    name: str
    args: dict

class Message(TypedDict):
    role: MessageRole
    content: str | None
    tool_calls: NotRequired[list[ToolCall] | None]
    tool_call_id: NotRequired[str]

