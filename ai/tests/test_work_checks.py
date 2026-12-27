from agenthire.models.seat_booking_plan import SeatBookingPlan
from agenthire.models.work_submission import WorkSubmission
from agenthire.work.check_work import check_work
from agenthire.work.simulate_last_seat_race import simulate_last_seat_race

locking_plan = SeatBookingPlan(locks_seat_before_saving=True, rejects_when_full=True, steps=["lock", "save"])
racing_plan = SeatBookingPlan(locks_seat_before_saving=False, rejects_when_full=True, steps=["read", "save"])


def test_locking_plan_lets_one_student_take_the_last_seat():
    assert simulate_last_seat_race(locking_plan, seats_left=1, students=2) == 1


def test_racing_plan_double_books():
    assert simulate_last_seat_race(racing_plan, seats_left=1, students=2) == 2


def test_check_work_fails_the_racing_plan():
    submission = WorkSubmission(project_id="p", agent_id="shade", title="t", plan=racing_plan, claims_done=True)
    checks = {check.test_name: check.passed for check in check_work(submission)}
    assert checks["no double booking on the last seat"] is False
    assert checks["a full event refuses new sign-ups"] is True
