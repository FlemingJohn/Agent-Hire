from pydantic import BaseModel


class SpeechMessage(BaseModel):
    agent_id: str
    text: str
    cuts_off: str = ""
    cut_after_seconds: float = 0
