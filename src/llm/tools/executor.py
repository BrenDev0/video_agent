import asyncio
from collections.abc import Awaitable

from ..domain import Message, MessageRole, ToolCall



def get_tool(tool_name: str): 
    pass


async def execute_tool_call(tool_call: ToolCall) -> Message:
    tool = get_tool(tool_call.name)

    if isinstance(Awaitable):
        result = await tool(**tool_call.args)

    else: 
        result =await asyncio.run(tool(**tool_call.args))

    return Message(
        role=MessageRole.TOOL,
        content=result,
        tool_call_id=tool_call.id
    )
