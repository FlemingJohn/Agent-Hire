from datetime import UTC, datetime

from agenthire.models.session_note import SessionNote
from agenthire.models.session_turn import SessionTurn
from agenthire.models.session_view import SessionView
from agenthire.models.whiteboard_diagram import WhiteboardDiagram
from agenthire.models.work_check import WorkCheck


class SessionBoard:
    def __init__(self) -> None:
        self.views: dict[str, SessionView] = {}

    def open(self, project_id: str, project_name: str, invite_code: str) -> SessionView:
        view = SessionView(project_id=project_id, project_name=project_name, invite_code=invite_code, stopped=False, finished=False)
        self.views[project_id] = view
        return view

    def view(self, project_id: str) -> SessionView:
        return self.views[project_id]

    def by_invite_code(self, invite_code: str) -> SessionView | None:
        return next((view for view in self.views.values() if view.invite_code == invite_code), None)

    def change(self, project_id: str, **changes: object) -> SessionView:
        updated = self.views[project_id].model_copy(update=changes)
        self.views[project_id] = updated
        return updated

    def add_turn(self, project_id: str, speaker_id: str, speaker_name: str, text: str, cuts_off: str = "") -> SessionView:
        turn = SessionTurn(speaker_id=speaker_id, speaker_name=speaker_name, text=text, cuts_off=cuts_off, spoken_at=datetime.now(UTC))
        return self.change(project_id, turns=[*self.view(project_id).turns, turn])

    def add_note(self, project_id: str, author_id: str, text: str) -> SessionView:
        return self.change(project_id, notes=[*self.view(project_id).notes, SessionNote(author_id=author_id, text=text)])

    def add_requirement(self, project_id: str, author_id: str, text: str) -> SessionView:
        requirement = SessionNote(author_id=author_id, text=text)
        return self.change(project_id, requirements=[*self.view(project_id).requirements, requirement])

    def put_diagram(self, project_id: str, diagram: WhiteboardDiagram) -> SessionView:
        others = [existing for existing in self.view(project_id).diagrams if existing.view != diagram.view]
        return self.change(project_id, diagrams=[*others, diagram])

    def add_work_checks(self, project_id: str, checks: list[WorkCheck]) -> SessionView:
        return self.change(project_id, work_checks=[*self.view(project_id).work_checks, *checks])
