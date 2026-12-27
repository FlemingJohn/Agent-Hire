from pydantic import BaseModel


class VoiceAssignment(BaseModel):
    agent_id: str
    name: str
    voice: str
    listens_to_client: bool
    invite_code: str
