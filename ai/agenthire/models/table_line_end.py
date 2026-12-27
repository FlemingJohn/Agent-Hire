from enum import StrEnum


class TableLineEnd(StrEnum):
    ONE = "one"
    ZERO_OR_ONE = "zeroOrOne"
    MANY = "many"
    ZERO_OR_MANY = "zeroOrMany"
