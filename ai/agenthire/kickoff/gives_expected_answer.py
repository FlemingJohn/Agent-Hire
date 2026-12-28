from agenthire.models.answer_kind import AnswerKind

moments = {"noon", "midnight", "today", "tomorrow", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}
passes_it_on = {"client", "client's", "brief", "unspecified", "undecided", "depends"}


def gives_expected_answer(answer: str, kinds: list[AnswerKind]) -> bool:
    words = [word.strip(".,:;?!'\"") for word in answer.casefold().split()]
    has_number = any(character.isdigit() for character in answer)
    if not words or passes_it_on & set(words):
        return False
    if AnswerKind.YES_OR_NO in kinds and words[0] not in {"yes", "no"}:
        return False
    if AnswerKind.WHEN in kinds and words[0] != "no" and not has_number and not moments & set(words):
        return False
    return has_number or not {AnswerKind.HOW_LONG, AnswerKind.HOW_MANY} & set(kinds)
