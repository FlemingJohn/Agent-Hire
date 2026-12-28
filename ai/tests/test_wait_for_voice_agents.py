from agenthire.voice import wait_for_voice_agents as waiting
from agenthire.voice.wait_for_voice_agents import wait_for_voice_agents

team = ["atlas", "nova", "forge"]


def answer_in_turn(monkeypatch, answers: list) -> None:
    async def next_answer(project_id: str) -> set[str]:
        answer = answers.pop(0) if len(answers) > 1 else answers[0]
        if isinstance(answer, Exception):
            raise answer
        return answer

    monkeypatch.setattr(waiting, "ready_voice_agents", next_answer)


async def test_waits_until_every_agent_is_ready(monkeypatch):
    answers = [set(), {"nova"}, ConnectionError("busy"), {"atlas", "nova", "forge"}]
    answer_in_turn(monkeypatch, answers)
    assert await wait_for_voice_agents("p1", team, pause_seconds=0) == []
    assert len(answers) == 1


async def test_gives_up_and_names_the_missing_agent(monkeypatch):
    answer_in_turn(monkeypatch, [{"atlas", "nova"}])
    assert await wait_for_voice_agents("p1", team, longest_wait_seconds=0.05, pause_seconds=0.01) == ["forge"]
