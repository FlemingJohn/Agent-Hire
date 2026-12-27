from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile

from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.hiring_progress import HiringProgress
from agenthire.models.project import Project
from server.brief_created import BriefCreated
from server.read_brief_file import read_brief_file
from server.run_hiring import run_hiring

briefs_router = APIRouter(prefix="/briefs", tags=["briefs"])


@briefs_router.post("")
async def create_brief(
    request: Request,
    project_name: str = Form(min_length=2, max_length=80),
    brief_text: str = Form(default=""),
    brief_file: UploadFile | None = File(default=None),
) -> BriefCreated:
    state = request.app.state.agenthire
    text = await read_brief_file(brief_file) if brief_file is not None else brief_text.strip()
    if len(text) < 20:
        raise HTTPException(status_code=422, detail="The brief needs at least a sentence or two")
    project_id = uuid4().hex[:10]
    state.network.projects.add(
        Project(project_id=project_id, name=project_name, brief_text=text[:12000], client_owner_id=f"client-{project_id}"),
        HiringProgress(project_id=project_id, project_name=project_name, phase=HiringPhase.READING_BRIEF),
    )
    state.run_in_background(run_hiring(state, project_id, {"project_id": project_id, "next_step": "read_brief"}))
    return BriefCreated(project_id=project_id)
