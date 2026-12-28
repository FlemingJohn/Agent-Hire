from pydantic import BaseModel, Field

from agenthire.models.agent_role import AgentRole
from agenthire.models.meeting_topic import MeetingTopic


class BusinessQuestion(BaseModel):
    topic: MeetingTopic = Field(description="The meeting topic during which the question fits best")
    asked_by: AgentRole
    question: str = Field(max_length=160, description="Spoken plain English, under 18 words, with no name at the start")
    changes_the_build: str = Field(description="What the team builds differently depending on the answer")
