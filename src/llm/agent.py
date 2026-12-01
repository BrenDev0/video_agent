from .domain import MessageRole
from .ports import Llm
from .tools import executor



class Agent:
    def __init__(
        self,
        llm: Llm,
        tools: set,
        max_iterations: int
    ):
        self._llm = llm
        self._tools = tools
        self._max_iterations = max_iterations


    async def turn(self, messages: list[dict]) -> list[dict]:
        iterations = 0
        while iterations <= self._max_iterations:
            llm_response = await self._llm.invoke(messages, self._tools)

            tool_calls = llm_response.get("tool_calls")

            if not tool_calls:
                messages.append(
                    dict(
                        role=MessageRole.ASSISTANT,
                        content=llm_response.get('content')
                    )
                )

                break

            else: 
                messages.append(dict(
                    role=MessageRole.ASSISTANT,
                    content=llm_response.get('content'),
                    tool_calls=tool_calls
                ))

                for call in tool_calls:
                    tool_result = await executor.execute_tool_call(call)

                    messages.append(tool_result)

            iterations +=1


        final_response = messages[-1].get('content').strip()
        return final_response

