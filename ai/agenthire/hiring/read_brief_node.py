from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.complete_roles import complete_roles
from agenthire.hiring.hiring_state import HiringState
from agenthire.hiring.read_brief_with_atlas import read_brief_with_atlas
from agenthire.models.hiring_phase import HiringPhase


async def read_brief_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project = network.projects.get(state["project_id"])
    network.projects.update_progress(project.project_id, phase=HiringPhase.READING_BRIEF)
    reading = await read_brief_with_atlas(runtime.context, project.project_id, project.name, project.brief_text)
    roles = complete_roles(reading.roles, network.agents.everyone())
    network.projects.update(project.project_id, goal=reading.goal, domain=reading.client_domain)
    network.projects.update_progress(project.project_id, goal=reading.goal, roles=roles)
    network.activity.record("atlas", project.project_id, "read_brief", f"Found {len(roles)} roles: {', '.join(role.role.value for role in roles)}")
    return {"next_step": "post_jobs"}
