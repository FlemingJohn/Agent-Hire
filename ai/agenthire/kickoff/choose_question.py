from agenthire.kickoff.best_question import best_question
from agenthire.kickoff.find_new_question import find_new_question
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_plan import kickoff_plan
from agenthire.kickoff.question_rules import most_cut_ins, wanted_cut_ins
from agenthire.models.business_question import BusinessQuestion


async def choose_question(context: KickoffContext, project_id: str, step_index: int, speaker_id: str, line: str) -> BusinessQuestion | None:
    network = context.network
    board = network.questions
    plan = kickoff_plan()
    topic = plan[step_index].topic
    if topic is None:
        return None
    asked = board.asked[project_id]
    prepared = board.prepared[project_id]
    may_cut_in = len(asked) < most_cut_ins and board.last_cut_in_step.get(project_id) != step_index - 1
    chances_left = sum(1 for step in plan[step_index + 1 :] if step.topic) // 2
    is_behind = len(asked) + chances_left < wanted_cut_ins
    fitting = [question for question in prepared if question.topic == topic or is_behind]
    known = [*asked, *(question.question for question in prepared)]
    try:
        new_question = await find_new_question(context, project_id, topic, speaker_id, line, known)
        candidates = [new_question] if new_question else []
        best = await best_question(context, project_id, line, [*candidates, *fitting] if may_cut_in else candidates)
    except Exception as error:
        network.activity.record(speaker_id, project_id, "choose_question", f"Nobody cut in: {type(error).__name__}", allowed=False)
        return None
    if best and not may_cut_in:
        board.prepare(project_id, [*prepared, best])
        return None
    return best
