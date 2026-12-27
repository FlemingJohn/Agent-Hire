def architecture_file() -> dict:
    return {
        "kind": "class",
        "items": [
            {"id": "web", "name": "Web app", "x": 0, "y": 120, "rows": [{"id": "web-1", "text": "Next.js event pages"}]},
            {"id": "api", "name": "API", "x": 300, "y": 120, "rows": [{"id": "api-1", "text": "FastAPI sign-up endpoint"}]},
            {"id": "database", "name": "Database", "x": 600, "y": 0, "rows": [{"id": "database-1", "text": "Postgres events and sign-ups"}]},
            {"id": "email", "name": "Email notice", "x": 600, "y": 240, "rows": [{"id": "email-1", "text": "Test inbox only"}]},
        ],
        "connections": [
            {"id": "web-api", "from": "web", "to": "api", "classLineType": "dependency", "middleLabel": "HTTPS"},
            {"id": "api-database", "from": "api", "to": "database", "classLineType": "dependency", "middleLabel": "locks the seat"},
            {"id": "api-email", "from": "api", "to": "email", "classLineType": "dependency", "middleLabel": "after sign-up"},
        ],
    }


def class_diagram_file() -> dict:
    return {
        "kind": "class",
        "items": [
            {"id": "event", "name": "Event", "x": 0, "y": 0, "rows": [
                {"id": "event-1", "text": "+ title: string"}, {"id": "event-2", "text": "+ seatsLeft: int"},
                {"id": "event-3", "text": "---"}, {"id": "event-4", "text": "+ isFull(): bool"}]},
            {"id": "student", "name": "Student", "x": 0, "y": 260, "rows": [
                {"id": "student-1", "text": "+ name: string"}, {"id": "student-2", "text": "---"}, {"id": "student-3", "text": "+ join(event): SignUp"}]},
            {"id": "sign-up", "name": "SignUp", "x": 320, "y": 120, "rows": [
                {"id": "sign-up-1", "text": "+ createdAt: datetime"}, {"id": "sign-up-2", "text": "+ status: string"}]},
        ],
        "connections": [
            {"id": "event-sign-up", "from": "event", "to": "sign-up", "classLineType": "composition", "startLabel": "1", "endLabel": "*"},
            {"id": "student-sign-up", "from": "student", "to": "sign-up", "classLineType": "association", "startLabel": "1", "endLabel": "*"},
        ],
    }


def entity_relationship_file() -> dict:
    return {
        "kind": "er",
        "items": [
            {"id": "events", "name": "events", "x": 0, "y": 0, "rows": [
                {"id": "events-1", "text": "PK id uuid"}, {"id": "events-2", "text": "title text"}, {"id": "events-3", "text": "seats_left int"}]},
            {"id": "students", "name": "students", "x": 0, "y": 260, "rows": [
                {"id": "students-1", "text": "PK id uuid"}, {"id": "students-2", "text": "name text"}]},
            {"id": "sign-ups", "name": "sign_ups", "x": 340, "y": 120, "rows": [
                {"id": "sign-ups-1", "text": "PK id uuid"}, {"id": "sign-ups-2", "text": "FK event_id uuid"}, {"id": "sign-ups-3", "text": "FK student_id uuid"}]},
        ],
        "connections": [
            {"id": "events-sign-ups", "from": "events", "to": "sign-ups", "startEnd": "one", "endEnd": "zeroOrMany"},
            {"id": "students-sign-ups", "from": "students", "to": "sign-ups", "startEnd": "one", "endEnd": "zeroOrMany"},
        ],
    }
