from agenthire.models.session_turn import SessionTurn


def meeting_transcript(turns: list[SessionTurn]) -> list[str]:
    return [f"{turn.speaker_name}: {turn.text}" for turn in turns]
