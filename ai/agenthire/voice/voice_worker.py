import asyncio

from livekit import rtc
from livekit.agents import NOT_GIVEN, Agent, AgentServer, AgentSession, JobContext, UserInputTranscribedEvent, cli
from livekit.plugins import gnani

from agenthire.voice.report_client_words import report_client_words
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
    )
    await session.start(
        agent=Agent(instructions=f"You are {assignment.name}. You only speak the lines the AgentHire network gives you."),
        room=context.room,
    )

    def speak_when_asked(packet: rtc.DataPacket) -> None:
        if packet.topic != "agent-speech":
            return
        message = SpeechMessage.model_validate_json(packet.data)
        if message.agent_id == assignment.agent_id:
            session.say(message.text, allow_interruptions=False)

    def pass_on_client_words(event: UserInputTranscribedEvent) -> None:
        if event.is_final and event.transcript.strip():
            asyncio.create_task(report_client_words(assignment.invite_code, event.transcript))

    context.room.on("data_received", speak_when_asked)
    if assignment.listens_to_client:
        session.on("user_input_transcribed", pass_on_client_words)


if __name__ == "__main__":
    cli.run_app(server)
