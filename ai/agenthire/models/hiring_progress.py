from pydantic import BaseModel, Field

from agenthire.models.candidate import Candidate
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.job_post import JobPost
from agenthire.models.role_requirement import RoleRequirement
from agenthire.models.team_member import TeamMember


class HiringProgress(BaseModel):
    project_id: str
    project_name: str
    phase: HiringPhase
    goal: str = ""
    roles: list[RoleRequirement] = Field(default_factory=list)
    posts: list[JobPost] = Field(default_factory=list)
    candidates: list[Candidate] = Field(default_factory=list)
    team: list[TeamMember] = Field(default_factory=list)
    trials_run: int = 0
    problem: str = ""
