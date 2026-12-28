from langchain.messages import AIMessage

from agenthire.rehearsal.tool_call_message import tool_call_message

lessons = {
    "atlas": "Agree on what done means before anyone starts building.",
    "nova": "Show people why an action is unavailable before they try it.",
    "forge": "Lock the shared row before checking what is left, so two requests cannot both win.",
}


def rehearsal_lessons(agent_id: str) -> list[AIMessage]:
    known = lessons.get(agent_id)
    return [tool_call_message(("LessonWriting", {"lessons": [known] if known else []}))]
