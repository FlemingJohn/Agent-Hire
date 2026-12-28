import asyncio
from time import monotonic

check_seconds = 0.1


class ClientFloor:
    def __init__(self) -> None:
        self.held_until: dict[str, float] = {}
        self.talking: dict[str, str] = {}
        self.cut_off: dict[str, str] = {}

    def take(self, project_id: str, seconds: float = 6) -> None:
        if not self.is_taken(project_id):
            self.cut_off[project_id] = self.talking.get(project_id, "")
        self.held_until[project_id] = monotonic() + seconds

    def give_back(self, project_id: str) -> None:
        self.held_until.pop(project_id, None)
        self.cut_off.pop(project_id, None)

    def is_taken(self, project_id: str) -> bool:
        return monotonic() < self.held_until.get(project_id, 0)

    async def wait_until_free(self, project_id: str) -> None:
        while self.is_taken(project_id):
            await asyncio.sleep(check_seconds)

    async def sleep_unless_taken(self, project_id: str, seconds: float) -> bool:
        until = monotonic() + seconds
        while monotonic() < until and not self.is_taken(project_id):
            await asyncio.sleep(min(check_seconds, max(0, until - monotonic())))
        return self.is_taken(project_id)
