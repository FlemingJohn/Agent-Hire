from typing import Literal

from pydantic import BaseModel, Field

from agenthire.models.agent_role import AgentRole


class QuestionSearch(BaseModel):
    reason: str = Field(description="One short sentence on what was new in the line, or why there is no question")
    new_point: str = Field(description="The exact words in the line that raise something new for the client's business, or empty")
    who_it_affects: Literal["customers", "client's staff", "client's money", "rules or privacy", "nobody at the client"]
    asked_by: AgentRole
    question: str = Field(max_length=160, description="Spoken plain English, under 18 words, with no name at the start, or empty when nothing new came up")
