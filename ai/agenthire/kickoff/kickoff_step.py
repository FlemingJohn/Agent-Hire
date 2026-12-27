from pydantic import BaseModel

from agenthire.models.agent_role import AgentRole


class KickoffStep(BaseModel):
    role: AgentRole
    prompt_name: str
