from langgraph.runtime import Runtime
from langgraph.types import interrupt

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.hiring_state import HiringState


async def paused_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    interrupt({"paused": True, "next_step": state["next_step"]})
    return {}
