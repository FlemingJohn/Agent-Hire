from server.run_container import application_module, needs_voice_worker


def test_container_uses_practice_agents_without_keys(monkeypatch):
    monkeypatch.delenv("AZURE_OPENAI_API_KEY", raising=False)
    assert application_module() == "server.rehearsal"


def test_container_uses_real_agents_with_keys(monkeypatch):
    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "test")
    assert application_module() == "server.main"


def test_voice_worker_needs_every_voice_key(monkeypatch):
    for name in ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"]:
        monkeypatch.setenv(name, "test")
    monkeypatch.delenv("GNANI_API_KEY", raising=False)
    assert not needs_voice_worker()
    monkeypatch.setenv("GNANI_API_KEY", "test")
    assert needs_voice_worker()
