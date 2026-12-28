from pydantic import BaseModel


class Chord(BaseModel):
    root: str
    notes: list[str]


PROGRESSION = [
    Chord(root="A", notes=["A", "C", "E"]),
    Chord(root="F", notes=["F", "A", "C"]),
    Chord(root="C", notes=["C", "E", "G"]),
    Chord(root="G", notes=["G", "B", "D"]),
]


def chord_for_bar(bar: int) -> Chord:
    return PROGRESSION[bar % len(PROGRESSION)]
