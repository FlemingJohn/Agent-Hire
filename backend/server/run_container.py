import os
import subprocess
import sys
import time
from collections.abc import Callable
from importlib import import_module
from uuid import uuid4

import uvicorn

from server.container_election import ContainerElection
from server.container_gate import ContainerGate
from server.container_identity import ContainerIdentity
from server.leave_soon import leave_soon
from server.meet_other_containers import meet_other_containers
from server.under_prefix import under_prefix

public_prefix = "/api"
meeting_path = f"{public_prefix}/container"


def application_module() -> str:
    return "server.main" if os.environ.get("AZURE_OPENAI_API_KEY") else "server.rehearsal"


def needs_voice_worker() -> bool:
    return all(os.environ.get(name) for name in ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET", "GNANI_API_KEY"])


def with_one_container(application, container_id: str, holds_projects: Callable[[], bool]):
    public_url = os.environ.get("AGENTHIRE_PUBLIC_URL", "")
    if not public_url:
        return application
    identity = ContainerIdentity(container_id=container_id, deployment_id=os.environ.get("VERCEL_DEPLOYMENT_ID", ""), started_at=time.time())
    election = ContainerElection(identity, meet_other_containers(f"{public_url}{meeting_path}"), leave_soon, holds_projects)
    return ContainerGate(application, election, meeting_path)


def main() -> None:
    port = int(os.environ["PORT"])
    container_id = uuid4().hex[:8]
    os.environ["AGENTHIRE_BACKEND_URL"] = f"http://127.0.0.1:{port}{public_prefix}"
    os.environ["AGENTHIRE_VOICE_WORKER_NAME"] = f"agenthire-voice-{container_id}"
    if needs_voice_worker():
        subprocess.Popen([sys.executable, "-m", "agenthire.voice.voice_worker", "start"])
    application = import_module(application_module()).application
    projects = application.state.agenthire.network.projects.projects
    guarded = with_one_container(under_prefix(application, public_prefix), container_id, lambda: bool(projects))
    uvicorn.run(guarded, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
