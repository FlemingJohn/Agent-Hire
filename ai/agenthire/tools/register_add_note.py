from mcp.server.fastmcp import FastMCP

from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.add_note_request import AddNoteRequest
from agenthire.tools.tool_reply import ToolReply
from agenthire.tools.verify_caller import verify_caller


def register_add_note(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Add a short discussion note to the shared whiteboard of the live session.")
    def add_note(request: AddNoteRequest) -> ToolReply:
        caller = verify_caller(network, request, "add_note")
        if isinstance(caller, ToolReply):
            return caller
        network.sessions.add_note(request.project_id, caller.agent_id, request.text)
        return ToolReply(accepted=True, message="Note added")
