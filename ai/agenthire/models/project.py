from pydantic import BaseModel, Field

from agenthire.models.project_status import ProjectStatus
from agenthire.models.team_member import TeamMember


class Project(BaseModel):
    project_id: str
    name: str
    brief_text: str
    client_owner_id: str
    status: ProjectStatus = ProjectStatus.HIRING
    goal: str = ""
    team: list[TeamMember] = Field(default_factory=list)
    paid: bool = False
    finished: bool = False
