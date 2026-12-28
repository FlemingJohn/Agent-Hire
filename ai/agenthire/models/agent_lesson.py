from datetime import datetime

from pydantic import BaseModel


class AgentLesson(BaseModel):
    agent_id: str
    text: str
    learned_at: datetime
