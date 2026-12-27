from pydantic import BaseModel

from agenthire.models.agent_role import AgentRole


class JobPost(BaseModel):
    job_id: str
    project_id: str
    role: AgentRole
    title: str
    skills: list[str]
    tokens_per_hour: int
    posted_by: str
    reached_agents: int = 0
