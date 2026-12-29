import asyncio

from server.container_election import ContainerElection
from server.container_identity import ContainerIdentity


def identity(name: str, started_at: float, deployment: str = "same") -> ContainerIdentity:
    return ContainerIdentity(container_id=name, deployment_id=deployment, started_at=started_at)


async def outcome(mine: ContainerIdentity, other: ContainerIdentity | None, holds_projects: bool = False) -> tuple[bool, int]:
    exits = []

    async def meet_others(_: ContainerIdentity) -> ContainerIdentity | None:
        return other

    election = ContainerElection(mine, meet_others, lambda: exits.append(1), lambda: holds_projects, first_meetings=3, pause_seconds=0)
    election.start()
    await asyncio.wait_for(election.decided.wait(), 1)
    election.task.cancel()
    return election.has_stepped_down, len(exits)


async def test_newer_container_leaves_once():
    assert await outcome(identity("new", 2), identity("old", 1)) == (True, 1)


async def test_older_container_stays():
    assert await outcome(identity("old", 1), identity("new", 2)) == (False, 0)


async def test_container_with_projects_never_leaves():
    older_and_busy = identity("old", 1).model_copy(update={"holds_projects": True})
    assert await outcome(identity("new", 2), identity("old", 1), holds_projects=True) == (False, 0)
    assert await outcome(identity("new", 2), older_and_busy, holds_projects=True) == (False, 0)


async def test_older_empty_container_leaves_for_one_with_projects():
    newer_and_busy = identity("new", 2).model_copy(update={"holds_projects": True})
    assert await outcome(identity("old", 1), newer_and_busy) == (True, 1)


async def test_lone_container_stays():
    assert await outcome(identity("only", 1), identity("only", 1)) == (False, 0)
    assert await outcome(identity("only", 1), None) == (False, 0)


async def test_container_from_another_deployment_is_ignored():
    assert await outcome(identity("new", 2), identity("old", 1, "other")) == (False, 0)


async def meetings_after_deciding(visited: bool) -> int:
    meetings = []

    async def meet_others(_: ContainerIdentity) -> None:
        meetings.append(1)

    election = ContainerElection(identity("only", 1), meet_others, lambda: None, lambda: False, first_meetings=1, pause_seconds=0, later_pause_seconds=0.01)
    if visited:
        election.note_visit()
    election.start()
    await election.decided.wait()
    await asyncio.sleep(0.1)
    election.task.cancel()
    return len(meetings) - 1


async def test_container_goes_quiet_when_nobody_visits():
    assert await meetings_after_deciding(visited=False) == 0
    assert await meetings_after_deciding(visited=True) > 0
