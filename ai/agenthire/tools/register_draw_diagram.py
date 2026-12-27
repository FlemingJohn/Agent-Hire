from mcp.server.fastmcp import FastMCP

from agenthire.models.whiteboard_diagram import WhiteboardDiagram
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.draw_diagram_request import DrawDiagramRequest
from agenthire.tools.tool_reply import ToolReply
from agenthire.tools.verify_caller import verify_caller


def register_draw_diagram(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Draw a diagram on the shared whiteboard as a Boxline diagram file. Use kind class for architecture and class diagrams, and kind er for database tables.")
    def draw_diagram(request: DrawDiagramRequest) -> ToolReply:
        caller = verify_caller(network, request, "draw_diagram")
        if isinstance(caller, ToolReply):
            return caller
        diagram = WhiteboardDiagram(view=request.view, title=request.title, drawn_by=caller.name, file=request.file)
        network.sessions.put_diagram(request.project_id, diagram)
        return ToolReply(accepted=True, message=f"{request.title} is on the whiteboard")
