from agenthire.kickoff.question_rules import shortest_line_words


def heard_part(line: str) -> str:
    words = line.split()
    if len(words) < shortest_line_words:
        return line
    return " ".join(words[: round(len(words) * 0.6)]).rstrip(".,;:!?") + "—"
