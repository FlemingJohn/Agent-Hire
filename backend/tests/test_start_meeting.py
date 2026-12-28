from server import start_meeting as starting
from tests.wait_for_phase import wait_for_phase


async def run_with_missing(client, monkeypatch, missing: list[str]) -> tuple[list[bool], list[dict]]:
    project_id = client.post("/briefs", data={"project_name": "Campus event sign-up app", "brief_text": "Students sign up for campus events from their phone."}).json()["project_id"]
    wait_for_phase(client, project_id, "waiting_for_approval")
    client.post(f"/projects/{project_id}/approval", json={"approved": True})
    state = client.app.state.agenthire
    state.network.sessions.open(project_id, "Campus event sign-up app", "invite")
    waiting = []

    async def wait_for_nobody(waited_project_id: str, agent_ids: list[str]) -> list[str]:
        waiting.append(state.network.sessions.view(waited_project_id).waiting_for_agents)
        return missing

    async def keep_waiting_flag(kickoff_state, kickoff_project_id: str, graph_input: dict) -> None:
        waiting.append(state.network.sessions.view(kickoff_project_id).waiting_for_agents)

    monkeypatch.setattr(starting, "wait_for_voice_agents", wait_for_nobody)
    monkeypatch.setattr(starting, "run_kickoff", keep_waiting_flag)
    await starting.start_meeting(state, project_id, ["atlas", "nova", "forge"])
    return waiting, client.get(f"/projects/{project_id}/activity").json()


async def test_the_meeting_starts_only_after_the_wait(client, monkeypatch):
    waiting, activity = await run_with_missing(client, monkeypatch, [])
    assert waiting == [True, False]
    assert not [record for record in activity if record["action"] == "join_room"]


async def test_a_missing_voice_is_shown_in_the_activity(client, monkeypatch):
    waiting, activity = await run_with_missing(client, monkeypatch, ["forge"])
    assert waiting == [True, False]
    assert [record["agent_id"] for record in activity if record["action"] == "join_room"] == ["forge"]
