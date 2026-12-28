from agenthire.models.answer_kind import AnswerKind

asked_with = {
    "who": AnswerKind.WHO,
    "which staff": AnswerKind.WHO,
    "until when": AnswerKind.WHEN,
    "when": AnswerKind.WHEN,
    "how long": AnswerKind.HOW_LONG,
    "how many": AnswerKind.HOW_MANY,
    "how much": AnswerKind.HOW_MANY,
}
yes_or_no_openings = ("can ", "could ", "should ", "do ", "does ", "is ", "are ", "may ", "must ", "will ")


def expected_answer(question: str) -> list[AnswerKind]:
    asked = question.casefold().strip()
    kinds = [AnswerKind.YES_OR_NO] if asked.startswith(yes_or_no_openings) else []
    for part in asked.replace(" and ", ",").split(","):
        opening = part.strip()
        kind = next((kind for words, kind in asked_with.items() if opening.startswith(f"{words} ") or opening.rstrip("?") == words), None)
        if kind and kind not in kinds:
            kinds.append(kind)
    return kinds or [AnswerKind.WHAT]
