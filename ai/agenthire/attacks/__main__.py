import sys

from agenthire.attacks.run_attack import run_attack
from agenthire.models.attack_kind import AttackKind


def main() -> None:
    kinds = [AttackKind(argument) for argument in sys.argv[1:]] or list(AttackKind)
    for kind in kinds:
        print(run_attack(kind).model_dump_json(indent=2))


main()
