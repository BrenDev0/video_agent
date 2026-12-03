import logging
from .domain import MessageRole, Message
from .ports import Llm
from .tools import executor

logger = logging.getLogger(__name__)



async def turn(
    messages: list[Message],
    llm: Llm,
    tools: set,
    max_iterations: int
) -> tuple[list[Message], str]:
    messages = list(messages)
    for _ in range(max_iterations):
        llm_response = await llm.invoke(messages, tools)

        tool_calls = llm_response.get("tool_calls")

        if not tool_calls:
            messages.append(
                Message(
                    role=MessageRole.ASSISTANT,
                    content=llm_response.get('content')
                )
            )

            break

        else: 
            messages.append(Message(
                role=MessageRole.ASSISTANT,
                content=llm_response.get('content'),
                tool_calls=tool_calls
            ))

            for call in tool_calls:
                tool_result = await executor.execute_tool_call(call)

                messages.append(tool_result)

        iterations +=1

    else:
        logger.warning("Max iterations met. Forcing final turn")
        messages.append(await force_final_turn(messages, llm))

    final_response = str(messages[-1]['content']).strip()
    return messages, final_response



async def force_final_turn(
    messages: list[Message],
    llm: Llm
) -> Message:
    prompt = """
        You have reached the max iterations for the turn.
        Inform the user that you have reached the maxium number of iterations,
        and formulate your response with the information you have.
        Explain that they can continue the work in a new turn.
    """
    messages = list(messages)
    messages.append(
         Message(
            role=MessageRole.SYSTEM,
            content=prompt
        )
    )
    response = await llm.invoke(messages=messages, tools=())

    content = response.get('content')
    if not content:
        raise ValueError("No response from llm provider")

    return Message(
        role=MessageRole.ASSISTANT,
        content=str(content).strip()
    )


