from livekit import api

from agenthire.network.agent_network import AgentNetwork
from agenthire.voice.voice_assignment import VoiceAssignment
from agenthire.voice.voice_worker_name import voice_worker_name


async def dispatch_voice_agents(network: AgentNetwork, project_id: str, room_name: str, invite_code: str) -> list[str]:
    dispatched = []
    async with api.LiveKitAPI() as livekit:
        for member in network.projects.get(project_id).team:
            profile = network.agents.get(member.agent_id)
            assignment = VoiceAssignment(
                agent_id=profile.agent_id,
                name=profile.name,
                voice=profile.voice,
                listens_to_client=profile.role.value == "project_manager",
                invite_code=invite_code,
            )
            await livekit.agent_dispatch.create_dispatch(
                api.CreateAgentDispatchRequest(agent_name=voice_worker_name(), room=room_name, metadata=assignment.model_dump_json())
            )
            dispatched.append(profile.agent_id)
    return dispatched
