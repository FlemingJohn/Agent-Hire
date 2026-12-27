from langgraph.runtime import Runtime
from langgraph.types import interrupt

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.hiring_state import HiringState
from agenthire.models.approval_decision import ApprovalDecision
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.project_status import ProjectStatus


async def wait_for_approval_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    team = network.projects.progress_of(project_id).team
    network.projects.update_progress(project_id, phase=HiringPhase.WAITING_FOR_APPROVAL)
    network.projects.update(project_id, status=ProjectStatus.WAITING_FOR_APPROVAL)
    decision = ApprovalDecision.model_validate(interrupt({"team": [member.model_dump() for member in team]}))
    if not decision.approved:
        network.projects.update_progress(project_id, phase=HiringPhase.FAILED, problem="The client started over")
        return {"next_step": "end"}
    for member in team:
        network.escrow.hold(project_id, member.agent_id, member.tokens_per_hour)
    network.projects.update(project_id, status=ProjectStatus.TEAM_APPROVED, team=team)
    network.projects.update_progress(project_id, phase=HiringPhase.APPROVED)
    network.activity.record("client", project_id, "approve_team", "The client approved the team")
    return {"next_step": "end"}
