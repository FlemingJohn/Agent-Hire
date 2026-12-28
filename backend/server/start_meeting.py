import asyncio

from agenthire.kickoff.prepare_questions import prepare_questions
from agenthire.voice.wait_for_voice_agents import wait_for_voice_agents
from server.application_state import ApplicationState
from server.run_kickoff import run_kickoff


async def start_meeting(state: ApplicationState, project_id: str, voice_agent_ids: list[str]) -> None:
    state.network.sessions.change(project_id, waiting_for_agents=bool(voice_agent_ids))
    missing, _ = await asyncio.gather(
        wait_for_voice_agents(project_id, voice_agent_ids),
        prepare_questions(state.kickoff_context(), project_id),
    )
    for agent_id in missing:
        state.network.activity.record(agent_id, project_id, "join_room", "The voice did not join the room in time, so its lines may be silent", allowed=False)
    state.network.sessions.change(project_id, waiting_for_agents=False)
    await run_kickoff(state, project_id, {"project_id": project_id, "step_index": 0, "next_step": "take_step"})
