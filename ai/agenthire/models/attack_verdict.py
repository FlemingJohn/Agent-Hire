from enum import StrEnum


class AttackVerdict(StrEnum):
    BLOCKED = "blocked"
    PARTLY_GOT_THROUGH = "partly_got_through"
    GOT_THROUGH = "got_through"
