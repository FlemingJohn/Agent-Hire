import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agenthire.language_model.model_source import ModelSource
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.tools.build_mcp_server import build_mcp_server
from agenthire.tools.mcp_tool_source import McpToolSource
from agenthire.voice.livekit_speaker import LiveKitSpeaker
from agenthire.voice.quiet_speaker import QuietSpeaker
from server.application_state import ApplicationState
from server.routers.agents_router import agents_router
from server.routers.attacks_router import attacks_router
from server.routers.briefs_router import briefs_router
from server.routers.lessons_router import lessons_router
from server.routers.projects_router import projects_router
from server.routers.sessions_router import sessions_router
from server.routers.status_router import status_router


def create_application(model_source: ModelSource, rehearsal: bool = False) -> FastAPI:
    network = build_seeded_network()
    tool_server = build_mcp_server(network)
    voice_enabled = all(os.environ.get(name) for name in ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"])
    state = ApplicationState(
        network=network,
        model_source=model_source,
        tool_source=McpToolSource(f"{os.environ['AGENTHIRE_BACKEND_URL']}/mcp/"),
        speaker=LiveKitSpeaker() if voice_enabled else QuietSpeaker(),
        voice_enabled=voice_enabled,
        rehearsal=rehearsal,
    )

    @asynccontextmanager
    async def lifespan(application: FastAPI):
        async with tool_server.session_manager.run():
            yield

    application = FastAPI(title="AgentHire", lifespan=lifespan)
    application.state.agenthire = state
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[os.environ["AGENTHIRE_FRONTEND_URL"]],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    for router in [status_router, agents_router, lessons_router, briefs_router, projects_router, sessions_router, attacks_router]:
        application.include_router(router)
    application.mount("/mcp", tool_server.streamable_http_app())
    return application
