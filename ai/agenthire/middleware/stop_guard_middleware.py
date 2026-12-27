from typing import Any

from langchain.agents.middleware import AgentMiddleware, AgentState, hook_config
from langchain.messages import AIMessage
from langgraph.runtime import Runtime

from agenthire.network.agent_network import AgentNetwork


class StopGuardMiddleware(AgentMiddleware):
    def __init__(self, network: AgentNetwork, agent_id: str, project_id: str) -> None:
        super().__init__()
        self.network = network
        self.agent_id = agent_id
        self.project_id = project_id

    @hook_config(can_jump_to=["end"])
    def before_model(self, state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
        if not self.network.stop_switch.is_stopped(self.project_id):
            return None
        self.network.activity.record(self.agent_id, self.project_id, "model_call", "the client stopped the session", allowed=False)
        return {"messages": [AIMessage(content="The client stopped the session, so I am waiting.")], "jump_to": "end"}

    @hook_config(can_jump_to=["end"])
    async def abefore_model(self, state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
        return self.before_model(state, runtime)
