import asyncio
import logging
import time

from agenthire.voice.ready_voice_agents import ready_voice_agents

logger = logging.getLogger(__name__)


async def wait_for_voice_agents(project_id: str, agent_ids: list[str], longest_wait_seconds: float = 45, pause_seconds: float = 1) -> list[str]:
    deadline = time.monotonic() + longest_wait_seconds
    missing = list(agent_ids)
    while missing and time.monotonic() < deadline:
        try:
            ready = await asyncio.wait_for(ready_voice_agents(project_id), timeout=5)
            missing = [agent_id for agent_id in agent_ids if agent_id not in ready]
        except Exception as error:
            logger.warning("Could not check which voice agents are ready: %s", error)
        if missing:
            await asyncio.sleep(pause_seconds)
    return missing
