from typing import Protocol




class Llm(Protocol):
    async def invoke(
        self,
        messages: list[dict],
        tools: set
    ) -> dict: ...