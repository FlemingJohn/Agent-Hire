from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.models.cut_in_reply import CutInReply
from agenthire.prompts.load_prompt import load_prompt


async def answer_cut_in(context: KickoffContext, project_id: str, speaker_id: str, line: str, asker_name: str, question: str) -> CutInReply | None:
    network = context.network
    speaker = network.agents.get(speaker_id)
    prompt = load_prompt(
        "meeting",
        "answer_cut_in",
        agent_name=speaker.name,
        role_title=speaker.role.value.replace("_", " "),
        brief=network.projects.get(project_id).brief_text,
        transcript=meeting_transcript(network.sessions.view(project_id)),
        line=line,
        asker_name=asker_name,
        question=question,
    )
    try:
        return await ask_for_structure(context, speaker_id, project_id, "answer_cut_in", prompt, CutInReply)
    except Exception as error:
        network.activity.record(speaker_id, project_id, "answer_cut_in", f"Could not answer: {type(error).__name__}", allowed=False)
        return None
