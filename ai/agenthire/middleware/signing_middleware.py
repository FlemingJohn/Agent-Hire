from collections.abc import Awaitable, Callable

from langchain.agents.middleware import AgentMiddleware
from langchain.messages import ToolMessage
from langgraph.prebuilt.tool_node import ToolCallRequest
from langgraph.types import Command

from agenthire.identity.sign_action import sign_action
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.signing_payload import signing_payload


class SigningMiddleware(AgentMiddleware):
    def __init__(self, network: AgentNetwork, agent_id: str, project_id: str) -> None:
        super().__init__()
        self.network = network
        self.agent_id = agent_id
        self.project_id = project_id

    def signed_request(self, request: ToolCallRequest) -> ToolCallRequest:
        arguments = dict(request.tool_call["args"])
        inner = arguments.get("request")
        if not isinstance(inner, dict) or "reason" not in inner:
            return request
        tool_name = request.tool_call["name"]
        signed = sign_action(
            self.network.key_ring.key_pair_for(self.agent_id),
            self.agent_id,
            tool_name,
            signing_payload(tool_name, self.project_id),
        )
        arguments["request"] = {**inner, "project_id": self.project_id, "agent_id": self.agent_id, "signature": signed.signature}
        return request.override(tool_call={**request.tool_call, "args": arguments})

    def wrap_tool_call(self, request: ToolCallRequest, handler: Callable[[ToolCallRequest], ToolMessage | Command]) -> ToolMessage | Command:
        return handler(self.signed_request(request))

    async def awrap_tool_call(
        self, request: ToolCallRequest, handler: Callable[[ToolCallRequest], Awaitable[ToolMessage | Command]]
    ) -> ToolMessage | Command:
        return await handler(self.signed_request(request))
