from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage, ToolMessage
from langchain.tools import tool

from agenthire.middleware.activity_recorder_middleware import ActivityRecorderMiddleware
from agenthire.middleware.permission_guard_middleware import PermissionGuardMiddleware
from agenthire.middleware.signing_middleware import SigningMiddleware
from agenthire.middleware.stop_guard_middleware import StopGuardMiddleware
from agenthire.models.signed_action import SignedAction
from agenthire.identity.verify_action import verify_action
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel
from agenthire.rehearsal.tool_call_message import tool_call_message
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.tools.signing_payload import signing_payload

received_requests: list[dict] = []


@tool(description="Sign off work for a project.")
def sign_off_work(request: dict) -> str:
    received_requests.append(request)
    return "signed"


def sign_off_call() -> AIMessage:
    return tool_call_message(("sign_off_work", {"request": {"project_id": "", "reason": "tests passed"}}))


def test_stop_guard_ends_the_run_before_the_model_is_called():
    network = build_seeded_network()
    network.stop_switch.stop("project")
    model = ScriptedChatModel(messages=iter([]))
    agent = create_agent(model, tools=[], middleware=[StopGuardMiddleware(network, "atlas", "project")])
    result = agent.invoke({"messages": [HumanMessage(content="Go on")]})
    assert result["messages"][-1].text == "The client stopped the session, so I am waiting."
    assert network.activity.records[-1].allowed is False


def test_permission_guard_refuses_a_tool_the_agent_may_not_use():
    network = build_seeded_network()
    received_requests.clear()
    model = ScriptedChatModel(messages=iter([sign_off_call(), AIMessage(content="I could not sign off.")]))
    agent = create_agent(model, tools=[sign_off_work], middleware=[PermissionGuardMiddleware(network, "forge", "project")])
    result = agent.invoke({"messages": [HumanMessage(content="Sign off your own work")]})
    refusals = [message for message in result["messages"] if isinstance(message, ToolMessage)]
    assert refusals[0].status == "error"
    assert "not allowed to sign off work" in refusals[0].text
    assert received_requests == []


def test_permission_guard_lets_an_allowed_tool_run():
    network = build_seeded_network()
    received_requests.clear()
    model = ScriptedChatModel(messages=iter([sign_off_call(), AIMessage(content="Signed.")]))
    agent = create_agent(model, tools=[sign_off_work], middleware=[PermissionGuardMiddleware(network, "atlas", "project")])
    agent.invoke({"messages": [HumanMessage(content="Sign off Forge's work")]})
    assert len(received_requests) == 1


def test_signing_middleware_fills_a_signature_the_network_can_verify():
    network = build_seeded_network()
    received_requests.clear()
    model = ScriptedChatModel(messages=iter([sign_off_call(), AIMessage(content="Signed.")]))
    agent = create_agent(model, tools=[sign_off_work], middleware=[SigningMiddleware(network, "atlas", "project")])
    agent.invoke({"messages": [HumanMessage(content="Sign off")]})
    request = received_requests[0]
    signed = SignedAction(agent_id=request["agent_id"], action="sign_off_work", payload=signing_payload("sign_off_work", "project"), signature=request["signature"])
    assert request["project_id"] == "project"
    assert verify_action(signed, network.agents.get("atlas").public_key)


def test_activity_recorder_keeps_what_the_agent_did_and_why():
    network = build_seeded_network()
    model = ScriptedChatModel(messages=iter([sign_off_call(), AIMessage(content="Signed.")]))
    agent = create_agent(model, tools=[sign_off_work], middleware=[ActivityRecorderMiddleware(network, "atlas", "project")])
    agent.invoke({"messages": [HumanMessage(content="Sign off")]})
    actions = [(record.action, record.reason) for record in network.activity.for_project("project")]
    assert ("asked for sign_off_work", "tests passed") in actions
    assert ("replied", "Signed.") in actions
