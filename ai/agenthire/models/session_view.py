from pydantic import BaseModel, Field

from agenthire.models.session_note import SessionNote
from agenthire.models.session_turn import SessionTurn
from agenthire.models.whiteboard_diagram import WhiteboardDiagram
from agenthire.models.work_check import WorkCheck


class SessionView(BaseModel):
    project_id: str
    project_name: str
    invite_code: str
    stopped: bool
    finished: bool
    waiting_for_agents: bool = False
    speaking_agent_id: str = ""
    turns: list[SessionTurn] = Field(default_factory=list)
    notes: list[SessionNote] = Field(default_factory=list)
    requirements: list[SessionNote] = Field(default_factory=list)
    diagrams: list[WhiteboardDiagram] = Field(default_factory=list)
    work_checks: list[WorkCheck] = Field(default_factory=list)
    signed_off: bool = False
