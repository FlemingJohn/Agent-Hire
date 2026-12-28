from agenthire.models.hiring_phase import HiringPhase
from server.application_state import ApplicationState

settled_phases = {HiringPhase.WAITING_FOR_APPROVAL, HiringPhase.APPROVED, HiringPhase.FAILED}


def is_working(state: ApplicationState, project_id: str) -> bool:
    view = state.network.sessions.views.get(project_id)
    if view is not None:
        return not view.finished
    return state.network.projects.progress_of(project_id).phase not in settled_phases
