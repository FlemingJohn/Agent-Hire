from agenthire.models.session_note import SessionNote


def written_notes(notes: list[SessionNote]) -> str:
    return "\n".join(f"- {note.text}" for note in notes) or "Nothing written yet."
