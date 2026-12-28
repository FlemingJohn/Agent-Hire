from pydantic import BaseModel


class SpokenLine(BaseModel):
    agent_id: str
    text: str
