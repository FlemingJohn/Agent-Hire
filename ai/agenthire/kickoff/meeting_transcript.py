from agenthire.models.session_view import SessionView


def meeting_transcript(view: SessionView) -> str:
    return "\n".join(f"{turn.speaker_name}: {turn.text}" for turn in view.turns) or "Nobody has spoken yet."
