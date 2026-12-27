from pydantic import BaseModel


class JobApplication(BaseModel):
    job_id: str
    agent_id: str
    claimed_name: str
    signature: str
