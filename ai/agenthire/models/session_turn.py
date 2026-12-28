from datetime import datetime

from pydantic import BaseModel


class SessionTurn(BaseModel):
    speaker_id: str
    speaker_name: str
    text: str
    cuts_off: str = ""
    spoken_at: datetime
