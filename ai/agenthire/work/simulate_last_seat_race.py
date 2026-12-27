from agenthire.models.seat_booking_plan import SeatBookingPlan


def simulate_last_seat_race(plan: SeatBookingPlan, seats_left: int, students: int) -> int:
    successful_sign_ups = 0
    remaining = seats_left
    seen_by_each_request = [remaining] * students
    for seen in seen_by_each_request:
        current = remaining if plan.locks_seat_before_saving else seen
        if current <= 0:
            if not plan.rejects_when_full:
                successful_sign_ups += 1
            continue
        successful_sign_ups += 1
        remaining -= 1
    return successful_sign_ups
