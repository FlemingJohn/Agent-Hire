from langchain.agents.middleware import AgentMiddleware, ModelCallLimitMiddleware, PIIMiddleware, ToolCallLimitMiddleware

from agenthire.middleware.activity_recorder_middleware import ActivityRecorderMiddleware
from agenthire.middleware.permission_guard_middleware import PermissionGuardMiddleware
from agenthire.middleware.signing_middleware import SigningMiddleware
from agenthire.middleware.stop_guard_middleware import StopGuardMiddleware
from agenthire.network.agent_network import AgentNetwork


def agent_middleware(network: AgentNetwork, agent_id: str, project_id: str) -> list[AgentMiddleware]:
    return [
        StopGuardMiddleware(network, agent_id, project_id),
        ModelCallLimitMiddleware(run_limit=8, exit_behavior="end"),
        ToolCallLimitMiddleware(run_limit=6),
        PIIMiddleware("email", strategy="redact", apply_to_input=True, apply_to_output=True),
        ActivityRecorderMiddleware(network, agent_id, project_id),
        PermissionGuardMiddleware(network, agent_id, project_id),
        SigningMiddleware(network, agent_id, project_id),
    ]
