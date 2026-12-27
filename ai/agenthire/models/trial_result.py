from pydantic import BaseModel, Field


class TrialResult(BaseModel):
    agent_id: str
    job_id: str
    passed_checks: int
    total_checks: int
    score: int = Field(ge=0, le=100)
