from pydantic import BaseModel, Field

from agenthire.models.answer_kind import AnswerKind
from agenthire.models.client_domain import ClientDomain
from agenthire.models.covered_subject import CoveredSubject
from agenthire.models.meeting_topic import MeetingTopic
from agenthire.models.teammate import Teammate


class MeetingBriefing(BaseModel):
    project_id: str = ""
    project_name: str = ""
    goal: str = ""
    client_brief: str = ""
    client_domain: ClientDomain | None = None
    teammates: list[Teammate] = Field(default_factory=list)
    transcript: list[str] = Field(default_factory=list)
    requirements: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
    private_notebook: list[str] = Field(default_factory=list)
    meeting_topics: list[MeetingTopic] = Field(default_factory=list)
    covered_subjects: list[CoveredSubject] = Field(default_factory=list)
    current_speaker: str = ""
    current_line: str = ""
    known_questions: list[str] = Field(default_factory=list)
    asked_questions: list[str] = Field(default_factory=list)
    candidate_questions: dict[int, str] = Field(default_factory=dict)
    asker: str = ""
    question: str = ""
    expected_answer: list[AnswerKind] = Field(default_factory=list)
    rejected_answer: str = ""
    client_said: str = ""
    test_results: list[str] = Field(default_factory=list)

    def as_message(self) -> str:
        return self.model_dump_json(exclude_defaults=True, indent=2)
