from pydantic import BaseModel, Field


class CutInReply(BaseModel):
    reason: str = Field(description="One short sentence on why this is a sensible choice")
    spoken: str = Field(max_length=400, description="What you say out loud, two or three short sentences")
    choice_to_confirm: str = Field(max_length=200, description="The choice the client must confirm, as one short written requirement")
