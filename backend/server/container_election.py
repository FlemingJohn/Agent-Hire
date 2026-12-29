import asyncio
import math
import time
from collections.abc import Awaitable, Callable

from server.container_identity import ContainerIdentity

MeetOthers = Callable[[ContainerIdentity], Awaitable[ContainerIdentity | None]]


class ContainerElection:
    def __init__(self, identity: ContainerIdentity, meet_others: MeetOthers, leave: Callable[[], None], holds_projects: Callable[[], bool], first_meetings: int = 8, pause_seconds: float = 0.2, later_pause_seconds: float = 3, quiet_after_seconds: float = 10) -> None:
        self.first_identity = identity
        self.holds_projects = holds_projects
        self.meet_others = meet_others
        self.leave = leave
        self.first_meetings = first_meetings
        self.pause_seconds = pause_seconds
        self.later_pause_seconds = later_pause_seconds
        self.quiet_after_seconds = quiet_after_seconds
        self.last_visit_at = -math.inf
        self.has_stepped_down = False
        self.decided = asyncio.Event()
        self.task: asyncio.Task | None = None

    @property
    def identity(self) -> ContainerIdentity:
        return self.first_identity.model_copy(update={"holds_projects": self.holds_projects()})

    def note_visit(self) -> None:
        self.last_visit_at = time.monotonic()

    def start(self) -> None:
        if self.task is None:
            self.task = asyncio.create_task(self.keep_meeting())

    def meet(self, other: ContainerIdentity) -> None:
        if self.identity.gives_way_to(other) and not self.has_stepped_down:
            self.has_stepped_down = True
            self.decided.set()
            self.leave()

    async def meet_once(self) -> None:
        other = await self.meet_others(self.identity)
        if other is not None:
            self.meet(other)

    async def keep_meeting(self) -> None:
        meetings = []
        for _ in range(self.first_meetings):
            meetings.append(asyncio.create_task(self.meet_once()))
            await asyncio.sleep(self.pause_seconds)
        await asyncio.gather(*meetings)
        self.decided.set()
        while not self.has_stepped_down:
            await asyncio.sleep(self.later_pause_seconds)
            if time.monotonic() - self.last_visit_at < self.quiet_after_seconds:
                await self.meet_once()
