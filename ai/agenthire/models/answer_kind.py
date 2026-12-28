from enum import StrEnum


class AnswerKind(StrEnum):
    WHO = "a person or a role"
    WHEN = "a time or a deadline"
    HOW_LONG = "a length of time with a number"
    HOW_MANY = "a number"
    YES_OR_NO = "yes or no"
    WHAT = "the exact thing asked for"
