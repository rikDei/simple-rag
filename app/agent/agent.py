import os

from fastapi import Depends
from langchain.agents import create_agent
from langchain.messages import SystemMessage
from langchain_nvidia import ChatNVIDIA
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import MessagesState
from langgraph.graph.state import CompiledStateGraph
from typing_extensions import Annotated

from app.agent.tools import TOOLS
from config import Settings

settings = Settings()


class MyState(MessagesState):
    pass


with open(
    os.path.join(os.getcwd(), "prompts", "chat_bot.md"), "r", encoding="UTF-8"
) as f:
    SYSTEM_PROMPT = SystemMessage(f.read())

MEMORY = InMemorySaver()

agent = create_agent(
    model=ChatNVIDIA(
        model="nvidia/nemotron-3-nano-30b-a3b",
        api_key=settings.NVIDIA_API_KEY.get_secret_value(),
        temperature=1,
        top_p=1,
        max_tokens=16384,
        reasoning_budget=16384,
        chat_template_kwargs={"enable_thinking": False},
    ),
    tools=TOOLS,
    system_prompt=SYSTEM_PROMPT,
    checkpointer=MEMORY,
)


def get_agent():
    global agent
    return agent


agent_dependency = Annotated[CompiledStateGraph, Depends(get_agent)]
