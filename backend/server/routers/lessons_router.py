from fastapi import APIRouter, Request

from agenthire.models.agent_lesson import AgentLesson

lessons_router = APIRouter(prefix="/lessons", tags=["agents"])


@lessons_router.get("")
def list_lessons(request: Request) -> list[AgentLesson]:
    return request.app.state.agenthire.network.notebooks.everyones_lessons()
