from dataclasses import dataclass
from enum import Enum
from typing import Any



class MessageRole(Enum):
    HUMAN = 'human'
    ASSISTANT = 'assistant'
    SYSTEM = 'system',
    TOOL = 'tool'


@dataclass(frozen=True)
class ToolCall:
    id: str
    name: str
    args: dict[str, Any]


@dataclass(frozen=True)
class Message:
    role: MessageRole
    content: str
    tool_calls: list[ToolCall] | None
    tool_call_id: str | None
