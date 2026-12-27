from pydantic import BaseModel


class ReputationChange(BaseModel):
    agent_id: str
    before: int
    after: int
    reason: str
