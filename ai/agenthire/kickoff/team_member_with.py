from agenthire.models.agent_role import AgentRole
from agenthire.models.project import Project
from agenthire.models.team_member import TeamMember


def lead_of(project: Project) -> TeamMember:
    return next(member for member in project.team if member.role == AgentRole.PROJECT_MANAGER)


def asker_for(project: Project, role: AgentRole, speaker_id: str) -> TeamMember | None:
    listeners = [member for member in project.team if member.agent_id != speaker_id]
    return next((member for member in listeners if member.role == role), listeners[0] if listeners else None)
