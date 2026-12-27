import time


def wait_for_phase(client, project_id: str, phase: str) -> dict:
    for attempt in range(100):
        progress = client.get(f"/projects/{project_id}/hiring").json()
        if progress["phase"] == phase:
            return progress
        time.sleep(0.05)
    raise AssertionError(f"hiring never reached {phase}, last seen {progress['phase']}")
