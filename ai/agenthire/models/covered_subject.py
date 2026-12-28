from enum import StrEnum


class CoveredSubject(StrEnum):
    LAST_ONE = "two people taking the last one at the same time"
    UNAVAILABLE = "showing what is unavailable and blocking it"
    WHAT_IS_LEFT = "showing how many are left"
    STACK = "which stack to use"
    DONE = "tests passing before sign-off"
