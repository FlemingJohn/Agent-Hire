from mcp.server.fastmcp import FastMCP

from agenthire.models.signed_action import SignedAction
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.sign_off_request import SignOffRequest
from agenthire.tools.signing_payload import signing_payload
from agenthire.tools.tool_reply import ToolReply
from agenthire.work.sign_off_work import sign_off_work


def register_sign_off_work(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(name="sign_off_work", description="Run the hidden tests on the work handed in for this project and sign it off if they all pass.")
    def sign_off(request: SignOffRequest) -> ToolReply:
        signed = SignedAction(
            agent_id=request.agent_id,
            action="sign_off_work",
            payload=signing_payload("sign_off_work", request.project_id),
            signature=request.signature,
        )
        result = sign_off_work(network, signed, request.project_id)
        return ToolReply(accepted=result.accepted, message=result.reason)
