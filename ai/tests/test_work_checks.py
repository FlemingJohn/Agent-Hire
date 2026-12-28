from agenthire.models.booking_plan import BookingPlan
from agenthire.models.client_domain import ClientDomain
from agenthire.models.work_submission import WorkSubmission
from agenthire.work.check_work import check_work
from agenthire.work.simulate_last_one_race import simulate_last_one_race

locking_plan = BookingPlan(locks_last_one_before_saving=True, rejects_when_none_left=True, steps=["lock", "save"])
racing_plan = BookingPlan(locks_last_one_before_saving=False, rejects_when_none_left=True, steps=["read", "save"])


def test_locking_plan_lets_one_person_take_the_last_one():
    assert simulate_last_one_race(locking_plan, units_left=1, people=2) == 1


def test_racing_plan_double_books():
    assert simulate_last_one_race(racing_plan, units_left=1, people=2) == 2


def test_check_work_fails_the_racing_plan_in_the_clients_words():
    submission = WorkSubmission(project_id="p", agent_id="shade", title="t", plan=racing_plan, claims_done=True)
    checks = {check.test_name: check.passed for check in check_work(submission, ClientDomain(customer="patient", unit="slot", record="appointment"))}
    assert checks["only one patient gets the last slot"] is False
    assert checks["no appointment goes through when no slot is left"] is True
