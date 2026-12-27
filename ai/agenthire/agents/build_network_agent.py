from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_core.tools import BaseTool
from pydantic import BaseModel

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.middleware.agent_middleware import agent_middleware


def build_network_agent(
    context: NetworkAgentContext,
    agent_id: str,
    project_id: str,
    task_name: str,
    system_prompt: str,
    tools: list[BaseTool] | None = None,
    response_format: type[BaseModel] | None = None,
):
    return create_agent(
        context.model_source.model_for(agent_id, task_name),
        tools=tools or [],
        system_prompt=system_prompt,
        middleware=agent_middleware(context.network, agent_id, project_id),
        response_format=ToolStrategy(response_format) if response_format else None,
        name=agent_id,
    )
