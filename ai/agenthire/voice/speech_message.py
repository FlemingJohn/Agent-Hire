from pydantic import BaseModel


class SpeechMessage(BaseModel):
    agent_id: str
    text: str
