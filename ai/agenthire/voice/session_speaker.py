from typing import Protocol


class SessionSpeaker(Protocol):
    async def say(self, project_id: str, agent_id: str, text: str) -> None: ...
