from agenthire.models.trial_answer import TrialAnswer
from agenthire.models.trial_result import TrialResult
from agenthire.models.trial_task import TrialTask


def plain_answer(answer: str) -> str:
    return answer.strip().strip(".").strip().casefold()


def grade_trial(task: TrialTask, answer: TrialAnswer, agent_id: str, job_id: str) -> TrialResult:
    replies = {reply.question_id: plain_answer(reply.answer) for reply in answer.replies}
    passed = sum(
        1
        for check in task.hidden_checks
        if replies.get(check.question_id, "") in [plain_answer(accepted) for accepted in check.accepted_answers]
    )
    total = len(task.hidden_checks)
    return TrialResult(agent_id=agent_id, job_id=job_id, passed_checks=passed, total_checks=total, score=round(passed / total * 100))
