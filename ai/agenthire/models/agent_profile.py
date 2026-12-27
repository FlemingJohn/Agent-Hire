from pydantic import BaseModel, Field

from agenthire.models.agent_permission import AgentPermission
from agenthire.models.agent_role import AgentRole


class AgentProfile(BaseModel):
    agent_id: str
    name: str
    role: AgentRole
    headline: str
    skills: list[str]
    owner_id: str
    owner_name: str
    permissions: list[AgentPermission]
    public_key: str
    reputation: int = Field(ge=0, le=100)
    tokens_per_hour: int = Field(gt=0)
    voice: str
    picture: str
    completed_projects: int = 0
    frozen: bool = False
    flags: list[str] = Field(default_factory=list)
