from agenthire.models.booking_plan import BookingPlan


def simulate_last_one_race(plan: BookingPlan, units_left: int, people: int) -> int:
    successful = 0
    remaining = units_left
    seen_by_each_request = [remaining] * people
    for seen in seen_by_each_request:
        current = remaining if plan.locks_last_one_before_saving else seen
        if current <= 0:
            if not plan.rejects_when_none_left:
                successful += 1
            continue
        successful += 1
        remaining -= 1
    return successful
