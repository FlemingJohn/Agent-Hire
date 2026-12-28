from livekit import rtc
from livekit.agents import NOT_GIVEN, Agent, AgentServer, AgentSession, JobContext, cli
from livekit.plugins import gnani

from agenthire.voice.client_listener import ClientListener
from agenthire.voice.speech_message import SpeechMessage
from agenthire.voice.voice_assignment import VoiceAssignment

server = AgentServer()


@server.rtc_session(agent_name="agenthire-voice")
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
    await session.start(agent=agent, room=context.room)

    def speak_when_asked(packet: rtc.DataPacket) -> None:
        if packet.topic != "agent-speech":
            return
        message = SpeechMessage.model_validate_json(packet.data)
        if message.agent_id == assignment.agent_id:
            session.say(message.text, allow_interruptions=False)

    context.room.on("data_received", speak_when_asked)
    await context.room.local_participant.set_attributes({"agent_id": assignment.agent_id, "ready": "yes"})


if __name__ == "__main__":
    cli.run_app(server)
