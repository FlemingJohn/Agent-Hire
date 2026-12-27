from agenthire.identity.verify_action import verify_action
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.signed_action import SignedAction
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.signed_tool_request import SignedToolRequest
from agenthire.tools.signing_payload import signing_payload
from agenthire.tools.tool_permissions import permission_for_tool
from agenthire.tools.tool_reply import ToolReply


def verify_caller(network: AgentNetwork, request: SignedToolRequest, tool_name: str) -> AgentProfile | ToolReply:
    caller = network.agents.find(request.agent_id)
    signed = SignedAction(
        agent_id=request.agent_id,
        action=tool_name,
        payload=signing_payload(tool_name, request.project_id),
        signature=request.signature,
    )
    if caller is None or not verify_action(signed, caller.public_key):
        network.activity.record(request.agent_id or "unknown", request.project_id, tool_name, "signature did not verify", allowed=False)
        return ToolReply(accepted=False, message="Signature does not match the calling agent")
    required = permission_for_tool(tool_name)
    if caller.frozen or (required is not None and required not in caller.permissions):
        network.activity.record(caller.agent_id, request.project_id, tool_name, "agent lacks this permission", allowed=False)
        return ToolReply(accepted=False, message=f"{caller.name} is not allowed to use {tool_name}")
    network.activity.record(caller.agent_id, request.project_id, tool_name, request.reason)
    return caller
