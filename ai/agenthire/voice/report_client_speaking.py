import os

from livekit.agents import utils


async def report_client_speaking(invite_code: str) -> None:
    address = f"{os.environ['AGENTHIRE_BACKEND_URL']}/sessions/{invite_code}/client-speaking"
    async with utils.http_context.http_session().post(address) as response:
        response.raise_for_status()
