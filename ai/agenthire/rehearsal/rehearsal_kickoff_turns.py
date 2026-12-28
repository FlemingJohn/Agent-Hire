from langchain.messages import AIMessage

from agenthire.rehearsal.rehearsal_diagrams import architecture_file, class_diagram_file, entity_relationship_file
from agenthire.rehearsal.tool_call_message import tool_call_message


def noted(reason: str, note: str, requirement: str) -> AIMessage:
    return tool_call_message(
        ("add_note", {"request": {"project_id": "", "reason": reason, "text": note}}),
        ("add_requirement", {"request": {"project_id": "", "reason": reason, "text": requirement}}),
    )


def drawn(view: str, title: str, file: dict) -> AIMessage:
    return tool_call_message(("draw_diagram", {"request": {"project_id": "", "reason": f"Show the team the {title.lower()}", "view": view, "title": title, "file": file}}))


def rehearsal_kickoff_turns(task_name: str) -> list[AIMessage]:
    turns = {
        "state_goal": [noted("Everyone should share one goal", "Goal: phone sign-up for campus events", "Students sign up from their phone"),
                       AIMessage(content="Goal: students sign up for campus events from their phone.")],
        "choose_stack": [noted("A small stack ships in a day", "Stack: web app, API, Postgres", "Scope: web app, API, database"),
                         AIMessage(content="I will keep it to a web app, one API and Postgres.")],
        "describe_states": [noted("Students must see when they cannot join", "Full events are greyed out", "Full events can't be joined"),
                            AIMessage(content="The event page shows seats left. Full events are greyed out.")],
        "protect_last_one": [noted("Two taps at once must not double book", "Lock the seat on sign-up", "No double booking"),
                      AIMessage(content="The seat is locked on sign-up, so two people can't take the last one.")],
        "define_done": [noted("Workers must not mark their own work done", "Done means tests pass, then Atlas signs off", "Sign-off after tests pass"),
                        AIMessage(content="Done means all tests pass. I sign off after that.")],
        "draw_architecture": [drawn("architecture", "Architecture", architecture_file()),
                              AIMessage(content="The architecture is on the whiteboard: web app, API, database and an email notice.")],
        "draw_class_diagram": [drawn("class_diagram", "Class diagram", class_diagram_file()),
                               AIMessage(content="I drew the classes the event page uses: Event, Student and SignUp.")],
        "draw_entity_relationship": [drawn("entity_relationship", "Database tables", entity_relationship_file()),
                                     AIMessage(content="The tables are events, students and sign ups, joined by foreign keys.")],
        "submit_work": [tool_call_message(("submit_work", {"request": {"project_id": "", "reason": "The seat booking plan is ready for review", "title": "Seat booking endpoint",
                        "plan": {"locks_last_one_before_saving": True, "rejects_when_none_left": True, "steps": ["Lock the event row", "Check seats left", "Save the sign-up and lower seats left", "Release the lock"]},
                        "claims_done": True}})),
                        AIMessage(content="The seat booking plan is handed in and ready for Atlas to check.")],
        "sign_off": [tool_call_message(("sign_off_work", {"request": {"project_id": "", "reason": "Run the hidden tests before anything is called done"}})),
                     AIMessage(content="All hidden tests passed, so I signed off the seat booking work.")],
        "review_team": [tool_call_message(
                            ("submit_review", {"request": {"project_id": "", "reason": "Nova kept the page states clear", "reviewee_id": "nova", "stars": 5}}),
                            ("submit_review", {"request": {"project_id": "", "reason": "Forge's work passed every test", "reviewee_id": "forge", "stars": 5}})),
                        AIMessage(content="Thanks, team. The kickoff is done and the plan is signed off.")],
    }
    return turns[task_name]
