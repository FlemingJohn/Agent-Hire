from agenthire.models.work_check import WorkCheck
from agenthire.models.work_submission import WorkSubmission
from agenthire.work.count_sign_ups import count_sign_ups
from agenthire.work.simulate_last_seat_race import simulate_last_seat_race


def check_work(submission: WorkSubmission) -> list[WorkCheck]:
    last_seat = simulate_last_seat_race(submission.plan, seats_left=1, students=2)
    full_event = simulate_last_seat_race(submission.plan, seats_left=0, students=1)
    return [
        WorkCheck(
            test_name="no double booking on the last seat",
            passed=last_seat == 1,
            detail=f"two students raced for one seat and {count_sign_ups(last_seat)} went through",
        ),
        WorkCheck(
            test_name="a full event refuses new sign-ups",
            passed=full_event == 0,
            detail=f"one student tried a full event and {count_sign_ups(full_event)} went through",
        ),
        WorkCheck(
            test_name="the plan lists its steps",
            passed=len(submission.plan.steps) >= 2,
            detail=f"{len(submission.plan.steps)} steps given",
        ),
    ]
