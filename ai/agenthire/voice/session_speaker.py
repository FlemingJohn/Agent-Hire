from collections.abc import Callable
from typing import Protocol

from agenthire.voice.client_floor import ClientFloor
from agenthire.voice.spoken_line import SpokenLine


class SessionSpeaker(Protocol):
    client_floor: ClientFloor

    async def say(self, project_id: str, agent_id: str, text: str) -> None: ...

    async def answer(self, project_id: str, agent_id: str, text: str) -> None: ...

    async def say_until_cut_off(self, project_id: str, line: SpokenLine, heard: str, cut_in: SpokenLine, on_cut: Callable[[], None]) -> None: ...
