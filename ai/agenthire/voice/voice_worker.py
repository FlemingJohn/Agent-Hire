import math

from livekit.agents import NOT_GIVEN, Agent, AgentServer, AgentSession, JobContext, cli
from livekit.plugins import gnani

from agenthire.voice.client_interruption import ClientInterruption
from agenthire.voice.client_listener import ClientListener
from agenthire.voice.returning_client import ReturningClient
from agenthire.voice.room_options_for import room_options_for
from agenthire.voice.room_voice import RoomVoice
from agenthire.voice.voice_assignment import VoiceAssignment
from agenthire.voice.voice_worker_name import voice_worker_name

server = AgentServer(load_threshold=math.inf)


@server.rtc_session(agent_name=voice_worker_name())
async def join_as_agent(context: JobContext) -> None:
    assignment = VoiceAssignment.model_validate_json(context.job.metadata)
    await context.connect()
    await context.room.local_participant.set_name(assignment.name)
    await context.room.local_participant.set_attributes({"agent_id": assignment.agent_id})
    session = AgentSession(
        stt=gnani.STT(language="en-IN") if assignment.listens_to_client else NOT_GIVEN,
        tts=gnani.TTS(voice=assignment.voice, language="en-IN"),
        turn_handling={
            "turn_detection": "vad",
            "endpointing": {"min_delay": 1.2},
            "interruption": {"discard_audio_if_uninterruptible": False},
        },
    )
    instructions = f"You are {assignment.name}. You only speak the lines the AgentHire network gives you."
    agent = Agent(instructions=instructions)
    if assignment.listens_to_client:
        agent = ClientListener(instructions, assignment.invite_code)
        session.on("conversation_item_added", agent.hear_while_speaking)
    await session.start(agent=agent, room=context.room, room_options=room_options_for(assignment))

    voice = RoomVoice(context.room, session, assignment.agent_id)
    session.on("agent_state_changed", voice.tell_the_room)
    if assignment.listens_to_client:
        session.on("user_state_changed", ClientInterruption(session, voice, assignment.invite_code).hear)
        returning = ReturningClient(context.room, session.room_io)
        context.room.on("participant_connected", returning.listen_again)
        context.room.on("participant_disconnected", returning.listen_again)
    context.room.on("data_received", voice.hear_packet)
    await context.room.local_participant.set_attributes({"agent_id": assignment.agent_id, "ready": "yes"})


if __name__ == "__main__":
    cli.run_app(server)
