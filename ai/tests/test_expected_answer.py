import pytest

from agenthire.kickoff.answer_cut_in import answer_cut_in
from agenthire.kickoff.expected_answer import expected_answer
from agenthire.kickoff.gives_expected_answer import gives_expected_answer
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.models.answer_kind import AnswerKind
from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel
from agenthire.rehearsal.tool_call_message import tool_call_message
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.voice.quiet_speaker import QuietSpeaker
from tests.hire_rehearsal_team import hire_rehearsal_team


@pytest.mark.parametrize(
    ("question", "kinds"),
    [
        ("Who handles misuse?", [AnswerKind.WHO]),
        ("How many people may wait?", [AnswerKind.HOW_MANY]),
        ("How long do we hold it?", [AnswerKind.HOW_LONG]),
        ("Until when can a customer cancel?", [AnswerKind.WHEN]),
        ("Can customers cancel or change, and until when?", [AnswerKind.YES_OR_NO, AnswerKind.WHEN]),
        ("Can customers cancel and until when?", [AnswerKind.YES_OR_NO, AnswerKind.WHEN]),
        ("What details may staff see?", [AnswerKind.WHAT]),
    ],
)
def test_the_question_decides_the_kind_of_answer(question, kinds):
    assert expected_answer(question) == kinds


def test_an_answer_without_the_asked_number_or_yes_is_refused():
    assert not gives_expected_answer("The staff decide.", [AnswerKind.HOW_MANY])
    assert gives_expected_answer("Up to 10 people.", [AnswerKind.HOW_MANY])
    assert gives_expected_answer("Until Friday.", [AnswerKind.WHEN])
    assert not gives_expected_answer("Until the retention period ends.", [AnswerKind.WHEN])
    assert not gives_expected_answer("The client decides.", [AnswerKind.WHO])
    assert not gives_expected_answer("Until noon.", [AnswerKind.YES_OR_NO, AnswerKind.WHEN])
    assert gives_expected_answer("Yes, until noon.", [AnswerKind.YES_OR_NO, AnswerKind.WHEN])


class MissesFirst(RehearsalModelSource):
    def __init__(self) -> None:
        super().__init__()
        self.answers = ["The staff decide.", "Up to 10 people."]

    def model_for(self, agent_id: str, task_name: str):
        reply = {"reason": "Fair", "direct_answer": self.answers.pop(0), "explanation": "Client, please confirm.", "choice_to_confirm": "A limit"}
        return ScriptedChatModel(messages=iter([tool_call_message(("CutInReply", reply))]))


async def test_an_answer_that_misses_the_question_is_asked_for_again():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "e1")
    network.sessions.open("e1", "Test", "invite")
    context = KickoffContext(network=network, model_source=MissesFirst(), tool_source=None, speaker=QuietSpeaker())
    reply = await answer_cut_in(context, "e1", "forge", "I will lock it.", "Nova", "How many people may wait?")
    assert reply.spoken == "Up to 10 people. Client, please confirm."
