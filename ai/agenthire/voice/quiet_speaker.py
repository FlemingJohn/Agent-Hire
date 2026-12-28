from collections.abc import Callable

from agenthire.voice.client_floor import ClientFloor
from agenthire.voice.spoken_line import SpokenLine


class QuietSpeaker:
    def __init__(self) -> None:
        self.spoken: list[tuple[str, str, str]] = []
        self.client_floor = ClientFloor()

    async def say(self, project_id: str, agent_id: str, text: str) -> None:
        self.spoken.append((project_id, agent_id, text))

    async def answer(self, project_id: str, agent_id: str, text: str) -> None:
        self.spoken.append((project_id, agent_id, text))

    async def say_until_cut_off(self, project_id: str, line: SpokenLine, heard: str, cut_in: SpokenLine, on_cut: Callable[[], None]) -> None:
        self.spoken.append((project_id, line.agent_id, heard))
        on_cut()
        self.spoken.append((project_id, cut_in.agent_id, cut_in.text))
