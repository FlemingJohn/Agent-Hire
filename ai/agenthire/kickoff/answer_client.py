from langchain.messages import HumanMessage

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.spoken_reply import spoken_reply
from agenthire.models.agent_role import AgentRole
from agenthire.prompts.load_prompt import load_prompt


async def answer_client(context: KickoffContext, project_id: str, client_words: str) -> str:
    network = context.network
    project = network.projects.get(project_id)
    lead = next(member for member in project.team if member.role == AgentRole.PROJECT_MANAGER)
    network.sessions.add_turn(project_id, "client", "Client", client_words)
    prompt = load_prompt("atlas", "answer_client", project_name=project.name, goal=project.goal, client_words=client_words)
    agent = build_network_agent(context, lead.agent_id, project_id, "answer_client", prompt)
    result = await agent.ainvoke({"messages": [HumanMessage(content=client_words)]})
    reply = spoken_reply(result["messages"])
    if reply:
        network.sessions.add_turn(project_id, lead.agent_id, lead.name, reply)
        await context.speaker.say(project_id, lead.agent_id, reply)
    return reply
