from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.hiring_state import HiringState


def route_hiring(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> str:
    if state["next_step"] != "end" and runtime.context.network.stop_switch.is_stopped(state["project_id"]):
        return "paused"
    return state["next_step"]
