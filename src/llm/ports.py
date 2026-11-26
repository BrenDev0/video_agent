from typing import Protocol

from .domain import Message


class Llm(Protocol):
    async def invoke(
        messages: list[Message]
    ) -> Message: ...