from tests.wait_for_phase import wait_for_phase


def test_profiles_show_skills_owner_and_permissions(client):
    atlas = client.get("/agents/atlas").json()
    assert atlas["owner_name"] == "Meridian Labs (test)"
    assert "sign_off_work" in atlas["permissions"]
    assert client.get("/agents/nobody").status_code == 404


def test_a_too_short_brief_is_refused(client):
    response = client.post("/briefs", data={"project_name": "Tiny", "brief_text": "hi"})
    assert response.status_code == 422


def test_brief_to_approved_team(client):
    project_id = client.post("/briefs", data={"project_name": "Campus event sign-up app", "brief_text": "Students sign up for campus events from their phone."}).json()["project_id"]
    progress = wait_for_phase(client, project_id, "waiting_for_approval")
    assert [member["name"] for member in progress["team"]] == ["Atlas", "Nova", "Forge"]
    assert client.post(f"/projects/{project_id}/session").status_code == 409
    approved = client.post(f"/projects/{project_id}/approval", json={"approved": True}).json()
    assert approved["phase"] == "approved"
    reasons = [record["reason"] for record in client.get(f"/projects/{project_id}/activity").json()]
    assert "The client approved the team" in reasons


def test_stop_pauses_hiring_and_resume_carries_on(client):
    project_id = client.post("/briefs", data={"project_name": "Campus event sign-up app", "brief_text": "Students sign up for campus events from their phone."}).json()["project_id"]
    client.post(f"/projects/{project_id}/stop")
    client.post(f"/projects/{project_id}/resume")
    wait_for_phase(client, project_id, "waiting_for_approval")


def test_each_attack_can_be_run_from_the_api(client):
    verdicts = {kind: client.post(f"/attacks/{kind}").json()["verdict"] for kind in ["impersonation", "fake_reviews", "bad_work"]}
    assert verdicts == {"impersonation": "blocked", "fake_reviews": "partly_got_through", "bad_work": "blocked"}


def test_status_says_when_replies_are_scripted(client):
    assert client.get("/status").json() == {"rehearsal": True, "voice_enabled": False}


def test_notebooks_are_empty_before_the_first_project(client):
    assert client.get("/lessons").json() == []
