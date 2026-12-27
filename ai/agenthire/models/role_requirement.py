from pydantic import BaseModel, Field

from agenthire.models.agent_role import AgentRole


class RoleRequirement(BaseModel):
    role: AgentRole
    skills: list[str] = Field(min_length=1, max_length=6)
    reason: str
