from langchain.messages import AIMessage
from langchain_core.language_models import BaseChatModel

from agenthire.rehearsal.rehearsal_brief_reading import rehearsal_brief_reading
from agenthire.rehearsal.rehearsal_kickoff_turns import rehearsal_kickoff_turns
from agenthire.rehearsal.rehearsal_trial_answers import rehearsal_trial_answers
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel


class RehearsalModelSource:
    def model_for(self, agent_id: str, task_name: str) -> BaseChatModel:
        if task_name == "read_brief":
            script = rehearsal_brief_reading()
        elif task_name == "trial":
            script = rehearsal_trial_answers(agent_id)
        elif task_name == "answer_client":
            script = [AIMessage(content="Thanks, I have noted that for the team.")]
        else:
            script = rehearsal_kickoff_turns(task_name)
        return ScriptedChatModel(messages=iter(script))
