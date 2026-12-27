from pydantic import BaseModel

from agenthire.models.agent_role import AgentRole


class TeamMember(BaseModel):
    agent_id: str
    name: str
    role: AgentRole
    reason: str
    match_score: int
    tokens_per_hour: int
