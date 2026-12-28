import asyncio
import time
from collections.abc import AsyncIterator, Callable


async def awake_signal(still_working: Callable[[], bool], longest_seconds: float = 240, pause_seconds: float = 5) -> AsyncIterator[str]:
    deadline = time.monotonic() + longest_seconds
    while still_working() and time.monotonic() < deadline:
        yield "."
        await asyncio.sleep(pause_seconds)
