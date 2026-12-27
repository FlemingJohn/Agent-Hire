import os

from livekit.agents import utils

from agenthire.voice.client_words import ClientWords


async def report_client_words(invite_code: str, text: str) -> None:
    address = f"{os.environ['AGENTHIRE_BACKEND_URL']}/sessions/{invite_code}/client-words"
    async with utils.http_context.http_session().post(address, json=ClientWords(text=text).model_dump()) as response:
        response.raise_for_status()
