from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.kickoff.private_notes import private_notes
from agenthire.models.meeting_briefing import MeetingBriefing
from agenthire.models.teammate import Teammate
from agenthire.network.agent_network import AgentNetwork


def meeting_briefing_for(network: AgentNetwork, project_id: str, agent_id: str, **details: object) -> MeetingBriefing:
    project = network.projects.get(project_id)
    view = network.sessions.view(project_id)
    known = {
        "project_id": project_id,
        "project_name": project.name,
        "goal": project.goal,
        "client_brief": project.brief_text,
        "client_domain": project.domain,
        "teammates": [
            Teammate(name=member.name, role=member.role.value.replace("_", " "), reviewee_id=member.agent_id)
            for member in project.team
            if member.agent_id != agent_id
        ],
        "transcript": meeting_transcript(view.turns),
        "requirements": [note.text for note in view.requirements],
        "notes": [note.text for note in view.notes],
        "private_notebook": private_notes(network, agent_id),
    }
    return MeetingBriefing(**{**known, **details})
