from pydantic import BaseModel

from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_step import AttackStep
from agenthire.models.attack_verdict import AttackVerdict


class AttackReport(BaseModel):
    kind: AttackKind
    attacker_name: str
    verdict: AttackVerdict
    what_it_tried: str
    how_the_network_responded: list[AttackStep]
    reputation_before: int
    reputation_after: int
    why_it_got_through: str = ""
