from typing import Any

from langchain.agents.middleware import AgentMiddleware, AgentState
from langchain.messages import AIMessage
from langgraph.runtime import Runtime

from agenthire.network.agent_network import AgentNetwork


class ActivityRecorderMiddleware(AgentMiddleware):
    def __init__(self, network: AgentNetwork, agent_id: str, project_id: str) -> None:
        super().__init__()
        self.network = network
        self.agent_id = agent_id
        self.project_id = project_id

    def after_model(self, state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
        latest = state["messages"][-1]
        if not isinstance(latest, AIMessage):
            return None
        for tool_call in latest.tool_calls:
            inner = tool_call["args"].get("request", tool_call["args"])
            reason = inner.get("reason", "") if isinstance(inner, dict) else ""
            self.network.activity.record(self.agent_id, self.project_id, f"asked for {tool_call['name']}", reason or "no reason given")
        if not latest.tool_calls and latest.text:
            self.network.activity.record(self.agent_id, self.project_id, "replied", latest.text[:160])
        return None

    async def aafter_model(self, state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
        return self.after_model(state, runtime)
