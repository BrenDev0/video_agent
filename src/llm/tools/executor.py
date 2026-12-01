import asyncio
from collections.abc import Awaitable
import inspect
from pydantic import BaseModel, Field

from ..domain import MessageRole


def tell_time(city: str):
    print("tool called with city: ", city)
    return "17:53"

class TellTime(BaseModel):
    "tell the time based on the city givin"
    city: str = Field(
        description="the city the user wants the time for"
    )


def get_tool(tool_name: str): 
    print("Searching tool registy for ", tool_name)
    resgistry = {
        'TellTime': tell_time
    }

    tool = resgistry.get(tool_name)

    if not tool:
        raise ValueError('No tool found')

    return tool


async def execute_tool_call(tool_call: dict) -> dict:
    tool = get_tool(tool_call['name'])

    if inspect.iscoroutinefunction(tool):
        result = await tool(**tool_call['args'])

    else: 
        result = await asyncio.to_thread(tool, **tool_call['args'])

    return dict(
        role=MessageRole.TOOL,
        content=result,
        tool_call_id=tool_call['id']
    )
