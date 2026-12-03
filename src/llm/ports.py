from typing import Protocol

from .domain import Message



class Llm(Protocol):
    async def invoke(
        self,
        messages: list[Message],
        tools: set
    ) -> Message: ...