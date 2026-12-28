from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.expected_answer import expected_answer
from agenthire.kickoff.gives_expected_answer import gives_expected_answer
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.models.cut_in_reply import CutInReply
from agenthire.prompts.load_prompt import load_prompt


async def answer_cut_in(context: KickoffContext, project_id: str, speaker_id: str, line: str, asker_name: str, question: str) -> CutInReply | None:
    network = context.network
    speaker = network.agents.get(speaker_id)
    prompt = load_prompt("meeting", "answer_cut_in", agent_name=speaker.name, role_title=speaker.role.value.replace("_", " "))
    kinds = expected_answer(question)
    briefing = meeting_briefing_for(network, project_id, speaker_id, current_line=line, asker=asker_name, question=question, expected_answer=kinds)
    try:
        reply = await ask_for_structure(context, speaker_id, project_id, "answer_cut_in", prompt, briefing, CutInReply)
        if reply and not gives_expected_answer(reply.direct_answer, kinds):
            retry = briefing.model_copy(update={"rejected_answer": reply.direct_answer})
            reply = await ask_for_structure(context, speaker_id, project_id, "answer_cut_in", prompt, retry, CutInReply) or reply
        return reply
    except Exception as error:
        network.activity.record(speaker_id, project_id, "answer_cut_in", f"Could not answer: {type(error).__name__}", allowed=False)
        return None
