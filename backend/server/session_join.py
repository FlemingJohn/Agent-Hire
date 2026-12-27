from pydantic import BaseModel


class SessionJoin(BaseModel):
    project_id: str
    invite_code: str
    voice_enabled: bool
    livekit_url: str = ""
    token: str = ""
