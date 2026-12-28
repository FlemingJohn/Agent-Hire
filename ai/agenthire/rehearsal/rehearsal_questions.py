from langchain.messages import AIMessage

from agenthire.rehearsal.tool_call_message import tool_call_message


def rehearsal_question_plan() -> list[AIMessage]:
    questions = [
        {"topic": "what the page shows", "asked_by": "project_manager", "question": "Can students cancel a sign-up, and until when?", "changes_the_build": "Adds a cancel button and gives the seat back"},
        {"topic": "what done means", "asked_by": "backend_developer", "question": "Which council members may add or cancel an event?", "changes_the_build": "Adds a staff page with its own access"},
        {"topic": "people and records", "asked_by": "project_manager", "question": "What may event organisers see about each student?", "changes_the_build": "Limits which student details are stored and shown"},
        {"topic": "taking the last place", "asked_by": "frontend_developer", "question": "Do students who miss out join a waiting list?", "changes_the_build": "Adds a waiting list that fills freed seats"},
        {"topic": "stored data", "asked_by": "frontend_developer", "question": "What happens to students who sign up and never come?", "changes_the_build": "Adds a no-show record"},
        {"topic": "system parts and email", "asked_by": "project_manager", "question": "Who tells students when an event is called off?", "changes_the_build": "Adds a cancelled event email"},
    ]
    return [tool_call_message(("QuestionPlan", {"reason": "The brief does not cover changes, staff or privacy", "questions": questions}))]


def rehearsal_question_search() -> list[AIMessage]:
    return [tool_call_message(("QuestionSearch", {"reason": "Nothing new for the client's business", "new_point": "", "who_it_affects": "nobody at the client", "asked_by": "project_manager", "question": ""}))]


def rehearsal_question_review() -> list[AIMessage]:
    verdicts = [{"number": 1, "already_answered_by": "", "harm_if_ignored": "The council has to fix it by hand", "score": 9}]
    return [tool_call_message(("QuestionReview", {"reason": "The council needs this from the first day", "verdicts": verdicts}))]


def rehearsal_cut_in_reply() -> list[AIMessage]:
    reply = {
        "reason": "It keeps popular events full and is simple to build",
        "direct_answer": "Yes, up to 24 hours before, and a council member decides the rest.",
        "explanation": "That keeps seats fair. Client, please confirm it.",
        "choice_to_confirm": "Changes are allowed up to 24 hours before",
    }
    return [tool_call_message(("CutInReply", reply))]
