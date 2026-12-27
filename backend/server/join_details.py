import os
from uuid import uuid4

from agenthire.voice.make_join_token import make_join_token
from agenthire.voice.room_name_for import room_name_for
from server.application_state import ApplicationState
from server.session_join import SessionJoin


def join_details(state: ApplicationState, project_id: str, invite_code: str, display_name: str) -> SessionJoin:
    if not state.voice_enabled:
        return SessionJoin(project_id=project_id, invite_code=invite_code, voice_enabled=False)
    token = make_join_token(room_name_for(project_id), f"person-{uuid4().hex[:6]}", display_name)
    return SessionJoin(project_id=project_id, invite_code=invite_code, voice_enabled=True, livekit_url=os.environ["LIVEKIT_URL"], token=token)
