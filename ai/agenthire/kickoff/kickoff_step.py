from pydantic import BaseModel

from agenthire.models.agent_role import AgentRole
from agenthire.models.meeting_topic import MeetingTopic


class KickoffStep(BaseModel):
    role: AgentRole
    prompt_name: str
    topic: MeetingTopic | None = None
