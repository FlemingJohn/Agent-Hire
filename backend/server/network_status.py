from pydantic import BaseModel


class NetworkStatus(BaseModel):
    rehearsal: bool
    voice_enabled: bool
