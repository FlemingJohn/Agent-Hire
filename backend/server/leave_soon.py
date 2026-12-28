import asyncio
import os
import signal


def leave_soon(grace_seconds: float = 2) -> None:
    asyncio.get_running_loop().call_later(grace_seconds, os.kill, os.getpid(), signal.SIGTERM)
