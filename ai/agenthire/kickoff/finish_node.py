from langgraph.runtime import Runtime

from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_state import KickoffState
from agenthire.kickoff.team_member_with import lead_of
from agenthire.models.project_status import ProjectStatus
from agenthire.reputation.apply_reviews import apply_reviews


async def finish_node(state: KickoffState, runtime: Runtime[KickoffContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    project = network.projects.get(project_id)
    view = network.sessions.view(project_id)
    if view.signed_off:
        for member in project.team:
            apply_reviews(network, member.agent_id, project_id)
        checked = [diagram.model_copy(update={"checked_by": "Atlas"}) for diagram in view.diagrams]
        network.sessions.change(project_id, diagrams=checked)
    for question in network.questions.prepared[project_id][-3:]:
        network.sessions.add_note(project_id, lead_of(project).agent_id, f"Open question: {question.question}")
    network.sessions.change(project_id, finished=True, speaking_agent_id="")
    network.projects.update(project_id, status=ProjectStatus.FINISHED)
    return {"next_step": "write_lessons"}
