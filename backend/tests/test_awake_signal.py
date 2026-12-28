from server.awake_signal import awake_signal


async def test_signal_lasts_while_agents_work():
    answers = iter([True, True, False])
    beats = [beat async for beat in awake_signal(lambda: next(answers), pause_seconds=0)]
    assert beats == [".", "."]


async def test_signal_stops_before_the_time_limit():
    beats = [beat async for beat in awake_signal(lambda: True, longest_seconds=0.05, pause_seconds=0.02)]
    assert 1 <= len(beats) <= 4


def test_unknown_project_gets_no_signal(client):
    assert client.get("/projects/missing/awake").status_code == 404
