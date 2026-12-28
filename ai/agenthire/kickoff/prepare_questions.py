from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.question_rules import already_covered
from agenthire.kickoff.team_member_with import lead_of
from agenthire.models.meeting_topic import MeetingTopic
from agenthire.models.question_plan import QuestionPlan
from agenthire.prompts.load_prompt import load_prompt


async def prepare_questions(context: KickoffContext, project_id: str) -> None:
    network = context.network
    project = network.projects.get(project_id)
    lead_id = lead_of(project).agent_id
    prompt = load_prompt("meeting", "prepare_questions", brief=project.brief_text, topics=", ".join(MeetingTopic), already_covered=already_covered)
    try:
        plan = await ask_for_structure(context, lead_id, project_id, "prepare_questions", prompt, QuestionPlan)
    except Exception as error:
        network.activity.record(lead_id, project_id, "prepare_questions", f"No questions were prepared: {type(error).__name__}", allowed=False)
        return
    if plan:
        network.questions.prepare(project_id, plan.questions)
        network.activity.record(lead_id, project_id, "prepare_questions", f"Prepared {len(plan.questions)} business questions from the brief")
