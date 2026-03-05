import logging
from collections.abc import AsyncGenerator
from uuid import uuid4

from fastapi import Depends
from langchain_core.runnables import RunnableConfig
from langgraph.graph.state import CompiledStateGraph
from typing_extensions import Annotated

from app.agent.agent import agent_dependency


class AgentService:
    def __init__(self, agent: CompiledStateGraph) -> None:
        self.agent = agent
        self.logger = logging.getLogger(__name__)

    async def chat(self, params) -> AsyncGenerator:
        config = RunnableConfig(
            run_id=uuid4(), configurable={"thread_id": params.thread_id}
        )

        async for message, metadata in self.agent.astream(
            input={"messages": params.message}, config=config, stream_mode="messages"
        ):
            self.logger.info(message, metadata)
            content: str = getattr(message, "content")
            if content:
                self.logger.info(content)
                yield f"data: {content}\n\n"


def get_agent_service(agent: agent_dependency):
    return AgentService(agent=agent)


agent_service = Annotated[AgentService, Depends(get_agent_service)]
