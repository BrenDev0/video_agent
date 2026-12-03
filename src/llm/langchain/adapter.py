from collections.abc import Sequence
from langchain_openai import ChatOpenAI
from pydantic import SecretStr, BaseModel

from src.core.exceptions import InternalServerError
from ..domain import MessageRole, Message


class LangchainLlm:
    def __init__(
        self,
        api_key: SecretStr,
        model: str,
        temperature: float
    ):
        self._model = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=temperature
        )


    async def invoke(
        self, 
        messages: list[Message],
        tools: Sequence[type[BaseModel]] = ()
    ) -> Message:
        model = self._model.bind_tools(list(tools)) if tools else self._model
        response = await model.ainvoke(messages)

        if not response:
            raise ValueError("No response from llm provider")

        return Message(
            role=MessageRole.ASSISTANT,
            content=response.content if response.content else None,
            tool_calls=response.tool_calls if response.tool_calls else None
        )