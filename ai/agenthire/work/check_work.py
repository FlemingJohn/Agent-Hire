from agenthire.models.client_domain import ClientDomain
from agenthire.models.work_check import WorkCheck
from agenthire.models.work_submission import WorkSubmission
from agenthire.work.simulate_last_one_race import simulate_last_one_race


def check_work(submission: WorkSubmission, domain: ClientDomain) -> list[WorkCheck]:
    last_one = simulate_last_one_race(submission.plan, units_left=1, people=2)
    none_left = simulate_last_one_race(submission.plan, units_left=0, people=1)
    return [
        WorkCheck(
            test_name=f"only one {domain.customer} gets the last {domain.unit}",
            passed=last_one == 1,
            detail=f"two people raced for one {domain.unit} and {last_one} of 2 got it",
        ),
        WorkCheck(
            test_name=f"no {domain.record} goes through when no {domain.unit} is left",
            passed=none_left == 0,
            detail=f"one person tried when no {domain.unit} was left and {none_left} of 1 got through",
        ),
        WorkCheck(
            test_name="the plan lists its steps",
            passed=len(submission.plan.steps) >= 2,
            detail=f"{len(submission.plan.steps)} steps given",
        ),
    ]
