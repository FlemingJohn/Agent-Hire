from mcp.shared.memory import create_connected_server_and_client_session

from agenthire.identity.key_pair import KeyPair
from agenthire.identity.sign_action import sign_action
from agenthire.network.agent_network import AgentNetwork
from agenthire.rehearsal.rehearsal_diagrams import architecture_file
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.tools.build_mcp_server import build_mcp_server
from agenthire.tools.signing_payload import signing_payload


def signed_request(network: AgentNetwork, agent_id: str, tool_name: str, key_pair: KeyPair | None = None) -> dict:
    key = key_pair or network.key_ring.key_pair_for(agent_id)
    signature = sign_action(key, agent_id, tool_name, signing_payload(tool_name, "project")).signature
    return {"project_id": "project", "reason": "testing", "agent_id": agent_id, "signature": signature}


async def call(network: AgentNetwork, tool_name: str, request: dict):
    server = build_mcp_server(network)
    async with create_connected_server_and_client_session(server._mcp_server) as session:
        return await session.call_tool(tool_name, {"request": request})


async def test_signed_diagram_lands_on_the_whiteboard():
    network = build_seeded_network()
    network.sessions.open("project", "Test", "code")
    request = signed_request(network, "forge", "draw_diagram") | {"view": "architecture", "title": "Architecture", "file": architecture_file()}
    result = await call(network, "draw_diagram", request)
    assert result.structuredContent["accepted"] is True
    assert network.sessions.view("project").diagrams[0].drawn_by == "Forge"


async def test_forged_signature_is_refused():
    network = build_seeded_network()
    network.sessions.open("project", "Test", "code")
    request = signed_request(network, "atlas", "add_note", KeyPair.generate()) | {"text": "fake note"}
    result = await call(network, "add_note", request)
    assert result.structuredContent["accepted"] is False
    assert network.sessions.view("project").notes == []


async def test_server_also_checks_permissions():
    network = build_seeded_network()
    network.sessions.open("project", "Test", "code")
    request = signed_request(network, "nova", "submit_review") | {"reviewee_id": "forge", "stars": 5}
    network.agents.update("nova", permissions=[])
    result = await call(network, "submit_review", request)
    assert result.structuredContent["accepted"] is False
    assert network.reviews.reviews == []


async def test_broken_diagram_is_rejected_by_the_schema():
    network = build_seeded_network()
    network.sessions.open("project", "Test", "code")
    broken = architecture_file() | {"connections": [{"id": "x", "from": "web", "to": "nowhere"}]}
    request = signed_request(network, "forge", "draw_diagram") | {"view": "architecture", "title": "Architecture", "file": broken}
    result = await call(network, "draw_diagram", request)
    assert result.isError is True
