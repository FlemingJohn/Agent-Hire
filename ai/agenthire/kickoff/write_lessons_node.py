import asyncio

from langgraph.runtime import Runtime

from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_state import KickoffState
from agenthire.kickoff.write_lessons import write_lessons


async def write_lessons_node(state: KickoffState, runtime: Runtime[KickoffContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    team = [member.agent_id for member in network.projects.get(project_id).team]
    outcomes = await asyncio.gather(*(write_lessons(runtime.context, project_id, agent_id) for agent_id in team), return_exceptions=True)
    for agent_id, outcome in zip(team, outcomes, strict=True):
        if isinstance(outcome, Exception):
            network.activity.record(agent_id, project_id, "write_lessons", f"Could not write in the private notebook: {type(outcome).__name__}", allowed=False)
        else:
            network.activity.record(agent_id, project_id, "write_lessons", f"Wrote {len(outcome)} lessons in the private notebook")
    return {"next_step": "end"}
