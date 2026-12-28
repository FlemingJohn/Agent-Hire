from pydantic import BaseModel


class SpeakingNotice(BaseModel):
    agent_id: str
    cuts_off: str = ""
