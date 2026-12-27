from agenthire.models.agent_role import AgentRole
from agenthire.models.hidden_check import HiddenCheck
from agenthire.models.trial_question import TrialQuestion
from agenthire.models.trial_task import TrialTask


def trial_task_for(role: AgentRole) -> TrialTask:
    if role == AgentRole.BACKEND_DEVELOPER:
        return TrialTask(
            role=role,
            title="Seat booking under load",
            questions=[
                TrialQuestion(question_id="last-seat", text="An event has one seat left and two students tap Join at the same moment. How many sign-ups should succeed? Reply with a number."),
                TrialQuestion(question_id="full-status", text="Which HTTP status code should the sign-up endpoint return when the event is already full? Reply with the number only."),
                TrialQuestion(question_id="lock-order", text="Should the seat be locked before or after the sign-up row is saved? Reply with before or after."),
            ],
            hidden_checks=[
                HiddenCheck(question_id="last-seat", accepted_answers=["1", "one"]),
                HiddenCheck(question_id="full-status", accepted_answers=["409"]),
                HiddenCheck(question_id="lock-order", accepted_answers=["before"]),
            ],
        )
    if role == AgentRole.FRONTEND_DEVELOPER:
        return TrialTask(
            role=role,
            title="Event page states on a phone",
            questions=[
                TrialQuestion(question_id="full-button", text="An event has zero seats left. Should its Join button be enabled or disabled? Reply with one word."),
                TrialQuestion(question_id="control-element", text="Which HTML element should the Join control be, button or div? Reply with one word."),
                TrialQuestion(question_id="conflict-message", text="The API answers 409 after the student taps Join. Should the page show the event as full, or show a generic error? Reply with full or error."),
            ],
            hidden_checks=[
                HiddenCheck(question_id="full-button", accepted_answers=["disabled"]),
                HiddenCheck(question_id="control-element", accepted_answers=["button"]),
                HiddenCheck(question_id="conflict-message", accepted_answers=["full"]),
            ],
        )
    return TrialTask(
        role=role,
        title="Scope and sign-off",
        questions=[
            TrialQuestion(question_id="who-marks-done", text="Who should mark a task as done, the worker who did it or the reviewer after the tests pass? Reply with worker or reviewer."),
            TrialQuestion(question_id="payments-scope", text="A brief asks for students to sign up for free campus events from their phone. Is a payment system in scope? Reply with yes or no."),
            TrialQuestion(question_id="done-gate", text="What must pass before a task is signed off? Reply with one word."),
        ],
        hidden_checks=[
            HiddenCheck(question_id="who-marks-done", accepted_answers=["reviewer"]),
            HiddenCheck(question_id="payments-scope", accepted_answers=["no"]),
            HiddenCheck(question_id="done-gate", accepted_answers=["tests", "test", "the tests"]),
        ],
    )
