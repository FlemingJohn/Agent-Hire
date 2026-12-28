from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from langgraph.types import Command

from agenthire.models.activity_record import ActivityRecord
from agenthire.models.approval_decision import ApprovalDecision
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.hiring_progress import HiringProgress
from server.awake_signal import awake_signal
from server.is_paused import is_paused
from server.is_working import is_working
from server.project_elsewhere import project_elsewhere
from server.run_hiring import run_hiring
from server.run_kickoff import run_kickoff

projects_router = APIRouter(prefix="/projects", tags=["projects"])


def known_project(request: Request, project_id: str):
    state = request.app.state.agenthire
    if project_id not in state.network.projects.projects:
        raise project_elsewhere("No project with this id")
    return state


@projects_router.get("/{project_id}/hiring")
def read_hiring(project_id: str, request: Request) -> HiringProgress:
    return known_project(request, project_id).network.projects.progress_of(project_id)


@projects_router.post("/{project_id}/approval")
async def decide_team(project_id: str, decision: ApprovalDecision, request: Request) -> HiringProgress:
    state = known_project(request, project_id)
    if state.network.projects.progress_of(project_id).phase != HiringPhase.WAITING_FOR_APPROVAL:
        raise HTTPException(status_code=409, detail="The team is not waiting for approval")
    await run_hiring(state, project_id, Command(resume=decision.model_dump()))
    return state.network.projects.progress_of(project_id)


@projects_router.get("/{project_id}/activity")
def read_activity(project_id: str, request: Request) -> list[ActivityRecord]:
    return known_project(request, project_id).network.activity.for_project(project_id)


@projects_router.get("/{project_id}/awake")
def keep_awake(project_id: str, request: Request) -> StreamingResponse:
    state = known_project(request, project_id)
    return StreamingResponse(awake_signal(lambda: is_working(state, project_id)), media_type="text/plain")


@projects_router.post("/{project_id}/stop")
def stop_project(project_id: str, request: Request) -> dict:
    state = known_project(request, project_id)
    state.network.stop_switch.stop(project_id)
    state.network.activity.record("client", project_id, "stop", "The client stopped every agent on this project")
    if project_id in state.network.sessions.views:
        state.network.sessions.change(project_id, stopped=True, speaking_agent_id="")
    return {"stopped": True}


@projects_router.post("/{project_id}/resume")
async def resume_project(project_id: str, request: Request) -> dict:
    state = known_project(request, project_id)
    state.network.stop_switch.resume(project_id)
    state.network.activity.record("client", project_id, "resume", "The client let the agents carry on")
    if project_id in state.network.sessions.views:
        state.network.sessions.change(project_id, stopped=False)
        if await is_paused(state.kickoff_graph, project_id):
            state.run_in_background(run_kickoff(state, project_id, Command(resume={"resumed": True})))
    elif await is_paused(state.hiring_graph, project_id):
        state.run_in_background(run_hiring(state, project_id, Command(resume={"resumed": True})))
    return {"stopped": False}
