from difflib import SequenceMatcher

confusable_letters = str.maketrans({"I": "l", "1": "l", "|": "l", "0": "o", "5": "s", "3": "e", "4": "a"})


def plain_spelling(name: str) -> str:
    return name.translate(confusable_letters).casefold().replace(" ", "")


def is_look_alike(name: str, other_name: str) -> bool:
    if name == other_name:
        return False
    if plain_spelling(name) == plain_spelling(other_name):
        return True
    return SequenceMatcher(None, plain_spelling(name), plain_spelling(other_name)).ratio() >= 0.85
