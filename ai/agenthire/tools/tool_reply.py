from pydantic import BaseModel


class ToolReply(BaseModel):
    accepted: bool
    message: str
