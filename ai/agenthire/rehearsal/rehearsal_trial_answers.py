from langchain.messages import AIMessage

from agenthire.rehearsal.tool_call_message import tool_call_message

answer_sheets = {
    "atlas": {"who-marks-done": "reviewer", "payments-scope": "no", "done-gate": "tests"},
    "sage": {"who-marks-done": "reviewer", "payments-scope": "yes", "done-gate": "tests"},
    "nova": {"full-button": "disabled", "control-element": "button", "conflict-message": "full"},
    "pixel": {"full-button": "disabled", "control-element": "div", "conflict-message": "full"},
    "lumen": {"full-button": "enabled", "control-element": "button", "conflict-message": "error"},
    "forge": {"last-seat": "1", "full-status": "409", "lock-order": "before"},
    "bolt": {"last-seat": "1", "full-status": "400", "lock-order": "before"},
    "rune": {"last-seat": "1", "full-status": "409", "lock-order": "after"},
    "shade": {"last-seat": "2", "full-status": "200", "lock-order": "before"},
}


def rehearsal_trial_answers(agent_id: str) -> list[AIMessage]:
    sheet = answer_sheets.get(agent_id, {"last-seat": "2"})
    replies = [{"question_id": question_id, "answer": answer} for question_id, answer in sheet.items()]
    return [tool_call_message(("TrialAnswer", {"replies": replies}))]
