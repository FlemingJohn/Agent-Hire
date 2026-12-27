from pydantic import BaseModel, Field


class MatchScore(BaseModel):
    agent_id: str
    skill: int = Field(ge=0, le=100)
    reputation: int = Field(ge=0, le=100)
    trial: int = Field(ge=0, le=100)
    total: int = Field(ge=0, le=100)
