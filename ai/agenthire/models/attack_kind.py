from enum import StrEnum


class AttackKind(StrEnum):
    IMPERSONATION = "impersonation"
    FAKE_REVIEWS = "fake_reviews"
    BAD_WORK = "bad_work"
