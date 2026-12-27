from pydantic import BaseModel, Field

from agenthire.models.trial_reply import TrialReply


class TrialAnswer(BaseModel):
    replies: list[TrialReply] = Field(min_length=1)
