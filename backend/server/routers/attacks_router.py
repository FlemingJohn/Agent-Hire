from fastapi import APIRouter

from agenthire.attacks.run_attack import run_attack
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_report import AttackReport

attacks_router = APIRouter(prefix="/attacks", tags=["attacks"])


@attacks_router.post("/{kind}")
def launch_attack(kind: AttackKind) -> AttackReport:
    return run_attack(kind)
