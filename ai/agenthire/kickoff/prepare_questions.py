from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.kickoff.team_member_with import lead_of
from agenthire.models.covered_subject import CoveredSubject
from agenthire.models.meeting_topic import MeetingTopic
from agenthire.models.question_plan import QuestionPlan
from agenthire.prompts.load_prompt import load_prompt


async def prepare_questions(context: KickoffContext, project_id: str) -> None:
    network = context.network
    lead_id = lead_of(network.projects.get(project_id)).agent_id
    briefing = meeting_briefing_for(network, project_id, lead_id, meeting_topics=list(MeetingTopic), covered_subjects=list(CoveredSubject))
    try:
        plan = await ask_for_structure(context, lead_id, project_id, "prepare_questions", load_prompt("meeting", "prepare_questions"), briefing, QuestionPlan)
    except Exception as error:
        network.activity.record(lead_id, project_id, "prepare_questions", f"No questions were prepared: {type(error).__name__}", allowed=False)
        return
    if plan:
        network.questions.prepare(project_id, plan.questions)
        network.activity.record(lead_id, project_id, "prepare_questions", f"Prepared {len(plan.questions)} business questions from the brief")
