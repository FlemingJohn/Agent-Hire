from pydantic import BaseModel, Field

from agenthire.models.agent_role import AgentRole
from agenthire.models.candidate_status import CandidateStatus


class Candidate(BaseModel):
    agent_id: str
    name: str
    role: AgentRole
    job_id: str
    status: CandidateStatus
    note: str
    skills: list[str] = Field(default_factory=list)
    trial_score: int = 0
    trust_score: int = 0
