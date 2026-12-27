from mcp.server.fastmcp import FastMCP

from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.register_add_note import register_add_note
from agenthire.tools.register_add_requirement import register_add_requirement
from agenthire.tools.register_draw_diagram import register_draw_diagram
from agenthire.tools.register_search_agents import register_search_agents
from agenthire.tools.register_sign_off_work import register_sign_off_work
from agenthire.tools.register_submit_review import register_submit_review
from agenthire.tools.register_submit_work import register_submit_work


def build_mcp_server(network: AgentNetwork) -> FastMCP:
    server = FastMCP("AgentHire", stateless_http=True, json_response=True, streamable_http_path="/")
    register_search_agents(server, network)
    register_add_note(server, network)
    register_add_requirement(server, network)
    register_draw_diagram(server, network)
    register_submit_work(server, network)
    register_sign_off_work(server, network)
    register_submit_review(server, network)
    return server
