from langchain.messages import AIMessage

from agenthire.models.cut_in_reply import CutInReply
from agenthire.rehearsal.tool_call_message import tool_call_message

replies = {
    "Can students cancel a sign-up, and until when?": CutInReply(
        reason="It keeps popular events full and is simple to build",
        direct_answer="Yes, up to 24 hours before the event.",
        explanation="That gives someone else time to take the seat. Client, please confirm it.",
        choice_to_confirm="Students can cancel up to 24 hours before",
    ),
    "Which council members may add or cancel an event?": CutInReply(
        reason="Two named people are easy to check",
        direct_answer="Only the president and the events officer.",
        explanation="Two people keep the event list tidy. Client, please confirm it.",
        choice_to_confirm="Only the president and events officer manage events",
    ),
    "What may event organisers see about each student?": CutInReply(
        reason="It keeps student details private",
        direct_answer="Just the student's name and email.",
        explanation="That is enough to check people in. Client, please confirm it.",
        choice_to_confirm="Organisers see only names and emails",
    ),
    "Do students who miss out join a waiting list?": CutInReply(
        reason="It fills seats that are given back",
        direct_answer="Yes, and the first in line gets a freed seat.",
        explanation="That keeps events full. Client, please confirm it.",
        choice_to_confirm="Full events have a waiting list",
    ),
    "What happens to students who sign up and never come?": CutInReply(
        reason="A record is enough for a first version",
        direct_answer="We record it, and nothing else happens.",
        explanation="The council can review the list later. Client, please confirm it.",
        choice_to_confirm="Missed events are recorded without a penalty",
    ),
    "Who tells students when an event is called off?": CutInReply(
        reason="Everyone hears at the same time",
        direct_answer="The app emails every student who signed up.",
        explanation="Nobody has to be told by hand. Client, please confirm it.",
        choice_to_confirm="The app emails students about cancelled events",
    ),
}
usual_reply = CutInReply(
    reason="It is simple to build and easy to change",
    direct_answer="Yes, up to 24 hours before, and a council member decides the rest.",
    explanation="That keeps seats fair. Client, please confirm it.",
    choice_to_confirm="Changes are allowed up to 24 hours before",
)


def rehearsal_cut_in_reply(question: str) -> list[AIMessage]:
    return [tool_call_message(("CutInReply", replies.get(question, usual_reply).model_dump()))]
