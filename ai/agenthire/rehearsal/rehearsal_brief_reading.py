from langchain.messages import AIMessage

from agenthire.rehearsal.tool_call_message import tool_call_message


def rehearsal_brief_reading() -> list[AIMessage]:
    return [
        tool_call_message(
            (
                "BriefReading",
                {
                    "goal": "Students sign up for campus events from their phone.",
                    "summary": "A mobile-friendly web app that lists campus events and lets students take a seat.",
                    "client_domain": {"customer": "student", "item": "event", "unit": "seat", "record": "sign-up", "action": "join", "staff": "council member"},
                    "roles": [
                        {"role": "project_manager", "skills": ["planning", "requirements", "testing"], "reason": "Someone has to plan the work and sign it off"},
                        {"role": "frontend_developer", "skills": ["react", "nextjs", "mobile pages"], "reason": "Students use it from their phone"},
                        {"role": "backend_developer", "skills": ["python", "fastapi", "postgres"], "reason": "Seats and sign-ups need an API and a database"},
                    ],
                },
            )
        )
    ]
