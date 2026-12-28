import pytest

elsewhere = "X-AgentHire-Elsewhere"


@pytest.mark.parametrize("path", ["/projects/missing/hiring", "/projects/missing/activity", "/projects/missing/session", "/sessions/missing"])
def test_unknown_project_may_live_in_another_container(client, path):
    reply = client.get(path)
    assert reply.status_code == 404
    assert reply.headers[elsewhere] == "yes"


def test_project_without_a_meeting_is_not_elsewhere(client):
    brief = {"project_name": "Clinic booking", "brief_text": "Patients book a doctor appointment slot from their phone."}
    project_id = client.post("/briefs", data=brief).json()["project_id"]
    reply = client.get(f"/projects/{project_id}/session")
    assert reply.status_code == 404
    assert elsewhere not in reply.headers
