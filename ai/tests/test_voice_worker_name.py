from agenthire.voice.voice_worker_name import voice_worker_name


def test_worker_has_a_default_name(monkeypatch):
    monkeypatch.delenv("AGENTHIRE_VOICE_WORKER_NAME", raising=False)
    assert voice_worker_name() == "agenthire-voice"


def test_each_container_can_name_its_worker(monkeypatch):
    monkeypatch.setenv("AGENTHIRE_VOICE_WORKER_NAME", "agenthire-voice-one")
    assert voice_worker_name() == "agenthire-voice-one"
