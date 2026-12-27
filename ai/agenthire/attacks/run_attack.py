from agenthire.attacks.run_bad_work_attack import run_bad_work_attack
from agenthire.attacks.run_fake_review_attack import run_fake_review_attack
from agenthire.attacks.run_impersonation_attack import run_impersonation_attack
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_report import AttackReport
from agenthire.seed.build_seeded_network import build_seeded_network


def run_attack(kind: AttackKind) -> AttackReport:
    network = build_seeded_network()
    if kind == AttackKind.IMPERSONATION:
        return run_impersonation_attack(network)
    if kind == AttackKind.FAKE_REVIEWS:
        return run_fake_review_attack(network)
    return run_bad_work_attack(network)
