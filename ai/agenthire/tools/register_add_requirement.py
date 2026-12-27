from mcp.server.fastmcp import FastMCP

from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.add_requirement_request import AddRequirementRequest
from agenthire.tools.tool_reply import ToolReply
from agenthire.tools.verify_caller import verify_caller


def register_add_requirement(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Add one line to the product requirements on the shared whiteboard.")
    def add_requirement(request: AddRequirementRequest) -> ToolReply:
        caller = verify_caller(network, request, "add_requirement")
        if isinstance(caller, ToolReply):
            return caller
        network.sessions.add_requirement(request.project_id, caller.agent_id, request.text)
        return ToolReply(accepted=True, message="Requirement added")
