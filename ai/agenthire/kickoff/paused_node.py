from langgraph.runtime import Runtime
from langgraph.types import interrupt

from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_state import KickoffState


async def paused_node(state: KickoffState, runtime: Runtime[KickoffContext]) -> dict:
    runtime.context.network.sessions.change(state["project_id"], stopped=True, speaking_agent_id="")
    interrupt({"paused": True, "step_index": state["step_index"]})
    runtime.context.network.sessions.change(state["project_id"], stopped=False)
    return {}
