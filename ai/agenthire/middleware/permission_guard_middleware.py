from collections.abc import Awaitable, Callable

from langchain.agents.middleware import AgentMiddleware
from langchain.messages import ToolMessage
from langgraph.prebuilt.tool_node import ToolCallRequest
from langgraph.types import Command

from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.tool_permissions import permission_for_tool


class PermissionGuardMiddleware(AgentMiddleware):
    def __init__(self, network: AgentNetwork, agent_id: str, project_id: str) -> None:
        super().__init__()
        self.network = network
        self.agent_id = agent_id
        self.project_id = project_id

    def refusal(self, request: ToolCallRequest) -> ToolMessage | None:
        tool_name = request.tool_call["name"]
        required = permission_for_tool(tool_name)
        profile = self.network.agents.get(self.agent_id)
        if required is None or (required in profile.permissions and not profile.frozen):
            return None
        self.network.activity.record(self.agent_id, self.project_id, tool_name, f"refused, {profile.name} lacks {required}", allowed=False)
        return ToolMessage(
            content=f"Refused: {profile.name} is not allowed to {required.value.replace('_', ' ')}.",
            tool_call_id=request.tool_call["id"],
            name=tool_name,
            status="error",
        )

    def wrap_tool_call(self, request: ToolCallRequest, handler: Callable[[ToolCallRequest], ToolMessage | Command]) -> ToolMessage | Command:
        return self.refusal(request) or handler(request)

    async def awrap_tool_call(
        self, request: ToolCallRequest, handler: Callable[[ToolCallRequest], Awaitable[ToolMessage | Command]]
    ) -> ToolMessage | Command:
        return self.refusal(request) or await handler(request)
