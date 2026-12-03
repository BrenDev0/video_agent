import asyncio
import inspect

from ..domain import MessageRole, Message, ToolCall

def get_tool(tool_name: str): 
    print("Searching tool registy for ", tool_name)
    resgistry = {}

    tool = resgistry.get(tool_name)

    if not tool:
        raise ValueError('No tool found')

    return tool


async def execute_tool_call(tool_call: ToolCall) -> Message:
    tool = get_tool(tool_call['name'])

    if inspect.iscoroutinefunction(tool):
        result = await tool(**tool_call['args'])

    else: 
        result = await asyncio.to_thread(tool, **tool_call['args'])

    return Message(
        role=MessageRole.TOOL,
        content=result,
        tool_call_id=tool_call['id']
    )
