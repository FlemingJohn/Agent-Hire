def speaking_seconds(text: str) -> float:
    return len(text.split()) / 2.6 + 0.8


def heard_seconds(text: str) -> float:
    return len(text.split()) / 3.7
