from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.kickoff.question_rules import already_covered, lowest_score
from agenthire.kickoff.team_member_with import lead_of
from agenthire.models.business_question import BusinessQuestion
from agenthire.models.question_review import QuestionReview
from agenthire.prompts.load_prompt import load_prompt


async def best_question(context: KickoffContext, project_id: str, line: str, candidates: list[BusinessQuestion]) -> BusinessQuestion | None:
    if not candidates:
        return None
    network = context.network
    project = network.projects.get(project_id)
    prompt = load_prompt(
        "meeting",
        "review_questions",
        brief=project.brief_text,
        transcript=meeting_transcript(network.sessions.view(project_id)),
        line=line,
        already_covered=already_covered,
        asked="\n".join(f"- {question}" for question in network.questions.asked[project_id]) or "None yet.",
        questions="\n".join(f"{number}. {candidate.question}" for number, candidate in enumerate(candidates, 1)),
    )
    review = await ask_for_structure(context, lead_of(project).agent_id, project_id, "review_questions", prompt, QuestionReview)
    scores = {verdict.number: verdict.score for verdict in review.verdicts if not verdict.already_answered_by.strip()} if review else {}
    ranked = sorted(enumerate(candidates, 1), key=lambda numbered: scores.get(numbered[0], 0), reverse=True)
    number, best = ranked[0]
    return best if scores.get(number, 0) >= lowest_score else None
