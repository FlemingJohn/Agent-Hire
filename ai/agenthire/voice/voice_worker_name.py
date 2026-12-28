import os


def voice_worker_name() -> str:
    return os.environ.get("AGENTHIRE_VOICE_WORKER_NAME", "agenthire-voice")
