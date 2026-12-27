from langchain.messages import HumanMessage

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.models.brief_reading import BriefReading
from agenthire.prompts.load_prompt import load_prompt


async def read_brief_with_atlas(context: NetworkAgentContext, project_id: str, project_name: str, brief_text: str) -> BriefReading:
    agent = build_network_agent(
        context,
        agent_id="atlas",
        project_id=project_id,
        task_name="read_brief",
        system_prompt=load_prompt("atlas", "read_brief"),
        response_format=BriefReading,
    )
    result = await agent.ainvoke({"messages": [HumanMessage(content=f"Project: {project_name}\n\nBrief:\n{brief_text}")]})
    return result["structured_response"]
