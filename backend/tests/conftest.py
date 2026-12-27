import os

import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("AGENTHIRE_BACKEND_URL", "http://testserver")
os.environ.setdefault("AGENTHIRE_FRONTEND_URL", "http://localhost:3000")


@pytest.fixture
def client():
    from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
    from server.create_application import create_application

    with TestClient(create_application(RehearsalModelSource(), rehearsal=True)) as test_client:
        yield test_client
