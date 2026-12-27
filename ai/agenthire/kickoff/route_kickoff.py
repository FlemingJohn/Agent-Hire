from langgraph.runtime import Runtime

from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_state import KickoffState


def route_kickoff(state: KickoffState, runtime: Runtime[KickoffContext]) -> str:
    if state["next_step"] != "end" and runtime.context.network.stop_switch.is_stopped(state["project_id"]):
        return "paused"
    return state["next_step"]
