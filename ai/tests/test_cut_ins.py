from agenthire.kickoff.heard_part import heard_part
from agenthire.kickoff.prepare_questions import prepare_questions
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.question_rules import most_cut_ins
from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel
from agenthire.rehearsal.tool_call_message import tool_call_message
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.voice.quiet_speaker import QuietSpeaker
from tests import test_kickoff_graph
from tests.hire_rehearsal_team import hire_rehearsal_team
from tests.test_kickoff_graph import run_kickoff


async def meeting(project_id: str):
    network = build_seeded_network()
    await hire_rehearsal_team(network, project_id)
    network.sessions.open(project_id, "Campus event sign-up app", "invite")
    await prepare_questions(KickoffContext(network=network, model_source=RehearsalModelSource(), tool_source=None, speaker=QuietSpeaker()), project_id)
    return network


class ScriptedQuestions(RehearsalModelSource):
    found = 0
    score = 9

    def model_for(self, agent_id: str, task_name: str):
        if task_name == "find_question":
            ScriptedQuestions.found += 1
            search = {"reason": "New", "new_point": "locked", "who_it_affects": "customers", "asked_by": "project_manager", "question": f"New question {ScriptedQuestions.found}?"}
            return ScriptedChatModel(messages=iter([tool_call_message(("QuestionSearch", search))]))
        if task_name == "review_questions":
            verdicts = [{"number": 1, "already_answered_by": "", "harm_if_ignored": "", "score": self.score}]
            return ScriptedChatModel(messages=iter([tool_call_message(("QuestionReview", {"reason": "It matters", "verdicts": verdicts}))]))
        return super().model_for(agent_id, task_name)


def use_source(monkeypatch, score: int) -> None:
    monkeypatch.setattr(ScriptedQuestions, "found", 0)
    monkeypatch.setattr(ScriptedQuestions, "score", score)
    monkeypatch.setattr(test_kickoff_graph, "RehearsalModelSource", ScriptedQuestions)


async def test_prepared_questions_cut_in_during_their_topic_and_get_an_answer():
    network = await meeting("c1")
    speaker = (await run_kickoff(network, "c1"))[4]
    turns = network.sessions.view("c1").turns
    cut = next(index for index, turn in enumerate(turns) if "Can students cancel" in turn.text)
    assert [turn.speaker_name for turn in turns[cut - 1 : cut + 2]] == ["Nova", "Atlas", "Nova"]
    assert [turn.cuts_off for turn in turns[cut - 1 : cut + 2]] == ["", "Nova", ""]
    asked = len(network.questions.asked["c1"])
    assert 2 <= asked <= most_cut_ins
    answers = {after.text for turn, after in zip(turns, turns[1:]) if turn.cuts_off}
    assert len(answers) == asked
    assert sum(note.text.startswith("To confirm with the client:") for note in network.sessions.view("c1").requirements) == asked
    assert len(speaker.spoken) == len(turns) == 11 + 2 * asked
    assert network.sessions.view("c1").signed_off


async def test_new_questions_stop_at_the_limit_and_never_come_twice_in_a_row(monkeypatch):
    use_source(monkeypatch, 9)
    network = await meeting("c2")
    await run_kickoff(network, "c2")
    turns = network.sessions.view("c2").turns
    questions = [index for index, turn in enumerate(turns) if "New question" in turn.text]
    assert len(network.questions.asked["c2"]) == most_cut_ins == len(questions)
    assert all(later - earlier > 3 for earlier, later in zip(questions, questions[1:]))
    assert any(note.text.startswith("Open question:") for note in network.sessions.view("c2").notes)


async def test_weak_questions_are_never_asked(monkeypatch):
    use_source(monkeypatch, 6)
    network = await meeting("c3")
    await run_kickoff(network, "c3")
    assert network.questions.asked["c3"] == []
    assert len(network.sessions.view("c3").turns) == 11


async def test_the_meeting_carries_on_when_a_question_check_fails(monkeypatch):
    class Broken(RehearsalModelSource):
        def model_for(self, agent_id: str, task_name: str):
            if task_name == "review_questions":
                raise ConnectionError("busy")
            return super().model_for(agent_id, task_name)

    monkeypatch.setattr(test_kickoff_graph, "RehearsalModelSource", Broken)
    network = await meeting("c4")
    await run_kickoff(network, "c4")
    assert network.sessions.view("c4").signed_off
    assert len(network.sessions.view("c4").turns) == 11


def test_long_lines_are_cut_and_short_lines_are_not():
    long_line = "The seat is locked on sign-up, so two people can't take the last one at once."
    assert heard_part(long_line) == "The seat is locked on sign-up, so two people can't—"
    assert heard_part("Done means all tests pass.") == "Done means all tests pass."
