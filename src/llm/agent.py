from .domain import Message, MessageRole
from .ports import Llm
from .tools import executor



class Agent:
    def __init__(
        self,
        llm: Llm,
        max_iterations: int
    ):
        self._llm = llm
        self._max_iterations = max_iterations


    async def turn(self, messages: list[Message]) -> list[Message]:
        iterations = 0
        while iterations <= self._max_iterations:
            llm_response = await self._llm.invoke(messages)

            tool_calls = getattr(llm_response, "tool_calls")

            if not tool_calls:
                messages.append(
                    Message(
                        role=MessageRole.ASSISTANT,
                        content=llm_response['content']
                    )
                )

                break

            else: 
                for call in tool_calls:
                    tool_result = await executor.execute_tool_call(call)

                    messages.append(tool_result)

            iterations +=1


        return messages

