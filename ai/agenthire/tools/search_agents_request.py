from pydantic import BaseModel, Field

from agenthire.models.agent_role import AgentRole


class SearchAgentsRequest(BaseModel):
    role: AgentRole
    skills: list[str] = Field(min_length=1)
