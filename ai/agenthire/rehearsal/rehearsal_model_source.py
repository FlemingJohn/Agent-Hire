from langchain.messages import AIMessage
from langchain_core.language_models import BaseChatModel

from agenthire.rehearsal.rehearsal_brief_reading import rehearsal_brief_reading
from agenthire.rehearsal.rehearsal_kickoff_turns import rehearsal_kickoff_turns
from agenthire.rehearsal.rehearsal_lessons import rehearsal_lessons
from agenthire.rehearsal.rehearsal_trial_answers import rehearsal_trial_answers
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel


class RehearsalModelSource:
    def __init__(self, speaking_pause_seconds: float = 0):
        self.speaking_pause_seconds = speaking_pause_seconds

    def model_for(self, agent_id: str, task_name: str) -> BaseChatModel:
        if task_name == "read_brief":
            script = rehearsal_brief_reading()
        elif task_name == "trial":
            script = rehearsal_trial_answers(agent_id)
        elif task_name == "write_lessons":
            script = rehearsal_lessons(agent_id)
        elif task_name == "answer_client":
            script = [AIMessage(content="Thanks, I have noted that for the team.")]
        else:
            return ScriptedChatModel(messages=iter(rehearsal_kickoff_turns(task_name)), pause_seconds=self.speaking_pause_seconds)
        return ScriptedChatModel(messages=iter(script))
