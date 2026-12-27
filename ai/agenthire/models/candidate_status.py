from enum import StrEnum


class CandidateStatus(StrEnum):
    APPLIED = "applied"
    PICKED = "picked"
    NOT_PICKED = "not_picked"
    REJECTED = "rejected"
