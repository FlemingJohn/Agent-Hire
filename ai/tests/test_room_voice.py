import asyncio
from types import SimpleNamespace

from agenthire.voice import room_voice
from agenthire.voice.room_voice import RoomVoice
from agenthire.voice.speaking_notice import SpeakingNotice
from agenthire.voice.speech_message import SpeechMessage


class FakeSession:
    def __init__(self) -> None:
        self.events: list[str] = []

    def say(self, text: str, allow_interruptions: bool) -> None:
        self.events.append(text)

    def interrupt(self, force: bool) -> None:
        self.events.append("stopped")


def packet(topic: str, message) -> SimpleNamespace:
    return SimpleNamespace(topic=topic, data=message.model_dump_json())


async def test_a_question_waits_for_the_line_and_then_stops_it(monkeypatch):
    monkeypatch.setattr(room_voice, "voice_making_seconds", 0)
    sent = []

    async def publish_data(data: str, topic: str) -> None:
        sent.append((topic, SpeakingNotice.model_validate_json(data)))

    room = SimpleNamespace(local_participant=SimpleNamespace(publish_data=publish_data))
    nova, forge = RoomVoice(room, FakeSession(), "nova"), RoomVoice(room, FakeSession(), "forge")
    question = packet("agent-speech", SpeechMessage(agent_id="nova", text="Wait, Forge.", cuts_off="forge", cut_after_seconds=0.01))
    line = packet("agent-speech", SpeechMessage(agent_id="forge", text="I will lock the seat."))
    for voice in [nova, forge]:
        voice.hear_packet(question)
        voice.hear_packet(line)
    await asyncio.sleep(0.03)
    assert nova.session.events == [] and forge.session.events == ["I will lock the seat."]
    nova.hear_packet(packet("agent-speaking", SpeakingNotice(agent_id="forge")))
    await asyncio.sleep(0.05)
    assert nova.session.events == ["Wait, Forge."]
    nova.tell_the_room(SimpleNamespace(new_state="speaking"))
    await asyncio.sleep(0.01)
    topic, notice = sent[0]
    forge.hear_packet(packet(topic, notice))
    assert forge.session.events == ["I will lock the seat.", "stopped"]
