from fastapi import APIRouter, Request

from server.network_status import NetworkStatus

status_router = APIRouter(tags=["status"])


@status_router.get("/status")
def read_status(request: Request) -> NetworkStatus:
    state = request.app.state.agenthire
    return NetworkStatus(rehearsal=state.rehearsal, voice_enabled=state.voice_enabled)
