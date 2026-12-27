from datetime import datetime

from pydantic import BaseModel


class ActivityRecord(BaseModel):
    agent_id: str
    project_id: str
    action: str
    reason: str
    allowed: bool
    recorded_at: datetime
