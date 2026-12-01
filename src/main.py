import asyncio
from src.llm.langchain.adapter import LangchainLlm
from src.core.settings import settings
from pydantic import SecretStr, BaseModel, Field
from src.llm.domain import MessageRole
from src.llm.agent import Agent
from src.llm.tools.executor import TellTime



async def main():
    llm = LangchainLlm(
        api_key=SecretStr(settings.OPENAI_API_KEY),
        model="gpt-5",
        temperature=0.5
    )

    messages = [
        dict(
            role=MessageRole.SYSTEM,
            content="You are a helpfull assistant answer all questions from the user"
        ),
        dict(
            role=MessageRole.HUMAN,
            content="what time is it in chicago?"
        )
    ]

    agent = Agent(
        llm=llm,
        tools=[TellTime],
        max_iterations=5
    )

    response = await agent.turn(messages)
    print(response, ':::::::::::')

    return 

if __name__ == '__main__':
    asyncio.run(main())