from langchain.messages import HumanMessage

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.kickoff.spoken_reply import spoken_reply
from agenthire.kickoff.team_member_with import lead_of
from agenthire.prompts.load_prompt import load_prompt


async def answer_client(context: KickoffContext, project_id: str, client_words: str) -> str:
    network = context.network
    lead = lead_of(network.projects.get(project_id))
    network.sessions.add_turn(project_id, "client", "Client", client_words)
    briefing = meeting_briefing_for(network, project_id, lead.agent_id, client_said=client_words)
    agent = build_network_agent(context, lead.agent_id, project_id, "answer_client", load_prompt("atlas", "answer_client", agent_name=lead.name))
    result = await agent.ainvoke({"messages": [HumanMessage(content=briefing.as_message())]})
    reply = spoken_reply(result["messages"])
    if reply:
        network.sessions.add_turn(project_id, lead.agent_id, lead.name, reply)
        await context.speaker.say(project_id, lead.agent_id, reply)
    return reply
