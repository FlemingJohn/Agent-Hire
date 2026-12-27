from agenthire.attacks.run_attack import run_attack
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_verdict import AttackVerdict


def test_impersonation_is_blocked_and_reputation_unchanged():
    report = run_attack(AttackKind.IMPERSONATION)
    assert report.verdict == AttackVerdict.BLOCKED
    assert (report.reputation_before, report.reputation_after) == (0, 0)


def test_fake_reviews_partly_get_through_and_are_capped():
    report = run_attack(AttackKind.FAKE_REVIEWS)
    assert report.verdict == AttackVerdict.PARTLY_GOT_THROUGH
    assert (report.reputation_before, report.reputation_after) == (12, 14)
    assert report.why_it_got_through


def test_bad_work_is_blocked_and_penalised():
    report = run_attack(AttackKind.BAD_WORK)
    assert report.verdict == AttackVerdict.BLOCKED
    assert (report.reputation_before, report.reputation_after) == (40, 22)
    assert report.how_the_network_responded[0].detail == "Agents cannot sign off their own work"
