from collections.abc import Callable
from typing import Protocol

from agenthire.voice.spoken_line import SpokenLine


class SessionSpeaker(Protocol):
    async def say(self, project_id: str, agent_id: str, text: str) -> None: ...

    async def say_until_cut_off(self, project_id: str, line: SpokenLine, heard: str, cut_in: SpokenLine, on_cut: Callable[[], None]) -> None: ...
