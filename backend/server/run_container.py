import os
import subprocess
import sys
from importlib import import_module
from uuid import uuid4

import uvicorn

from server.under_prefix import under_prefix

public_prefix = "/api"


def application_module() -> str:
    return "server.main" if os.environ.get("AZURE_OPENAI_API_KEY") else "server.rehearsal"


def needs_voice_worker() -> bool:
    return all(os.environ.get(name) for name in ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET", "GNANI_API_KEY"])


def main() -> None:
    port = int(os.environ["PORT"])
    os.environ["AGENTHIRE_BACKEND_URL"] = f"http://127.0.0.1:{port}{public_prefix}"
    os.environ["AGENTHIRE_VOICE_WORKER_NAME"] = f"agenthire-voice-{uuid4().hex[:8]}"
    if needs_voice_worker():
        subprocess.Popen([sys.executable, "-m", "agenthire.voice.voice_worker", "start"])
    application = import_module(application_module()).application
    uvicorn.run(under_prefix(application, public_prefix), host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
