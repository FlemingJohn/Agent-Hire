from langchain.messages import HumanMessage
from pydantic import BaseModel

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.models.meeting_briefing import MeetingBriefing


async def ask_for_structure[Reply: BaseModel](context: NetworkAgentContext, agent_id: str, project_id: str, task_name: str, prompt: str, briefing: MeetingBriefing, reply_type: type[Reply]) -> Reply | None:
    agent = build_network_agent(context, agent_id, project_id, task_name, prompt, response_format=reply_type)
    result = await agent.ainvoke({"messages": [HumanMessage(content=briefing.as_message())]})
    return result.get("structured_response")
