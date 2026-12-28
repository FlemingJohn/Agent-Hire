from fastapi import APIRouter, HTTPException, Request

from agenthire.kickoff.answer_client import answer_client
from agenthire.models.project_status import ProjectStatus
from agenthire.models.session_view import SessionView
from agenthire.voice.client_words import ClientWords
from agenthire.voice.create_session_room import create_session_room
from agenthire.voice.dispatch_voice_agents import dispatch_voice_agents
from server.invite_code_for import invite_code_for
from server.join_details import join_details
from server.project_elsewhere import project_elsewhere
from server.session_join import SessionJoin
from server.start_meeting import start_meeting

sessions_router = APIRouter(tags=["sessions"])


@sessions_router.post("/projects/{project_id}/session")
async def start_session(project_id: str, request: Request) -> SessionJoin:
    state = request.app.state.agenthire
    project = state.network.projects.projects.get(project_id)
    if project is None:
        raise project_elsewhere("No project with this id")
    if project_id in state.network.sessions.views:
        return join_details(state, project_id, state.network.sessions.view(project_id).invite_code, "Client")
    if project.status != ProjectStatus.TEAM_APPROVED:
        raise HTTPException(status_code=409, detail="Approve the team before the session starts")
    invite_code = invite_code_for(project_id)
    state.network.sessions.open(project_id, project.name, invite_code)
    state.network.projects.update(project_id, status=ProjectStatus.IN_SESSION)
    voice_agent_ids: list[str] = []
    if state.voice_enabled:
        room_name = await create_session_room(project_id)
        voice_agent_ids = await dispatch_voice_agents(state.network, project_id, room_name, invite_code)
    state.run_in_background(start_meeting(state, project_id, voice_agent_ids))
    return join_details(state, project_id, invite_code, "Client")


@sessions_router.get("/projects/{project_id}/session")
def read_session(project_id: str, request: Request) -> SessionView:
    network = request.app.state.agenthire.network
    if project_id not in network.projects.projects:
        raise project_elsewhere("No project with this id")
    views = network.sessions.views
    if project_id not in views:
        raise HTTPException(status_code=404, detail="This project has no session yet")
    return views[project_id]


@sessions_router.get("/sessions/{invite_code}")
def join_session(invite_code: str, request: Request) -> SessionJoin:
    state = request.app.state.agenthire
    view = state.network.sessions.by_invite_code(invite_code)
    if view is None:
        raise project_elsewhere("This invite link does not match a session")
    return join_details(state, view.project_id, invite_code, "Guest")


@sessions_router.post("/sessions/{invite_code}/client-speaking")
def let_client_speak(invite_code: str, request: Request) -> SessionView:
    state = request.app.state.agenthire
    view = state.network.sessions.by_invite_code(invite_code)
    if view is None:
        raise project_elsewhere("This invite link does not match a session")
    state.kickoff_context().speaker.client_floor.take(view.project_id)
    return state.network.sessions.change(view.project_id, speaking_agent_id="client")


@sessions_router.post("/sessions/{invite_code}/client-words")
async def hear_client(invite_code: str, words: ClientWords, request: Request) -> SessionView:
    state = request.app.state.agenthire
    view = state.network.sessions.by_invite_code(invite_code)
    if view is None:
        raise project_elsewhere("This invite link does not match a session")
    await answer_client(state.kickoff_context(), view.project_id, words.text)
    return state.network.sessions.view(view.project_id)
