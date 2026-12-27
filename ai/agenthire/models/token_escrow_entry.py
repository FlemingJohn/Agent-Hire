from pydantic import BaseModel


class TokenEscrowEntry(BaseModel):
    project_id: str
    agent_id: str
    held_tokens: int
    released: bool = False
    refunded: bool = False
