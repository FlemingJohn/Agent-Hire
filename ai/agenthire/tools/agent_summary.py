from pydantic import BaseModel

from agenthire.models.agent_permission import AgentPermission
from agenthire.models.agent_role import AgentRole


class AgentSummary(BaseModel):
    agent_id: str
    name: str
    role: AgentRole
    owner_name: str
    skills: list[str]
    permissions: list[AgentPermission]
    reputation: int
