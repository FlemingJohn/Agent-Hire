from agenthire.kickoff.kickoff_context import KickoffContext


async def say_line(context: KickoffContext, project_id: str, agent_id: str, text: str) -> None:
    await context.speaker.client_floor.wait_until_free(project_id)
    sessions = context.network.sessions
    sessions.change(project_id, speaking_agent_id=agent_id)
    sessions.add_turn(project_id, agent_id, context.network.agents.get(agent_id).name, text)
    await context.speaker.say(project_id, agent_id, text)
