from typing import Literal

from pydantic import BaseModel

from agenthire.models.agent_permission import AgentPermission
from agenthire.models.agent_role import AgentRole


class SeedAgent(BaseModel):
    agent_id: str
    name: str
    role: AgentRole
    headline: str
    skills: list[str]
    owner_id: str
    owner_name: str
    permissions: list[AgentPermission]
    reputation: int
    tokens_per_hour: int
    voice: str
    picture: str
    completed_projects: int
    persona: str
    application_behaviour: Literal["honest", "impersonate_atlas", "stray_key"] = "honest"
