from pydantic import BaseModel


class IdentityCheck(BaseModel):
    agent_id: str
    verified: bool
    reason: str
