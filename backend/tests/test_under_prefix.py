from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
from fastapi.testclient import TestClient
from server.create_application import create_application
from server.under_prefix import under_prefix


def test_routes_answer_only_under_the_prefix():
    application = create_application(RehearsalModelSource(), rehearsal=True)
    with TestClient(under_prefix(application, "/api")) as client:
        assert client.get("/api/status").json()["rehearsal"] is True
        assert client.get("/status").status_code == 404
