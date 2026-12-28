from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.kickoff.question_rules import lowest_score
from agenthire.kickoff.team_member_with import lead_of
from agenthire.models.business_question import BusinessQuestion
from agenthire.models.covered_subject import CoveredSubject
from agenthire.models.question_review import QuestionReview
from agenthire.prompts.load_prompt import load_prompt


async def best_question(context: KickoffContext, project_id: str, line: str, candidates: list[BusinessQuestion]) -> BusinessQuestion | None:
    if not candidates:
        return None
    network = context.network
    lead_id = lead_of(network.projects.get(project_id)).agent_id
    briefing = meeting_briefing_for(
        network,
        project_id,
        lead_id,
        covered_subjects=list(CoveredSubject),
        current_line=line,
        asked_questions=network.questions.asked[project_id],
        candidate_questions={number: candidate.question for number, candidate in enumerate(candidates, 1)},
    )
    review = await ask_for_structure(context, lead_id, project_id, "review_questions", load_prompt("meeting", "review_questions"), briefing, QuestionReview)
    scores = {verdict.number: verdict.score for verdict in review.verdicts if not verdict.already_answered_by.strip()} if review else {}
    number, best = max(enumerate(candidates, 1), key=lambda numbered: scores.get(numbered[0], 0))
    return best if scores.get(number, 0) >= lowest_score else None
