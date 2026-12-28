from agenthire.models.meeting_briefing import MeetingBriefing
from agenthire.rehearsal.rehearsal_cut_in_reply import rehearsal_cut_in_reply
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel


class CutInChatModel(ScriptedChatModel):
    async def _agenerate(self, messages, stop=None, run_manager=None, **kwargs):
        briefing = next(message for message in reversed(messages) if message.type == "human")
        question = MeetingBriefing.model_validate_json(briefing.content).question
        self.messages = iter(rehearsal_cut_in_reply(question))
        return await super()._agenerate(messages, stop=stop, run_manager=run_manager, **kwargs)
