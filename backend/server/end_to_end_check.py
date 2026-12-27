import asyncio
import os
import subprocess
import sys
import time
from pathlib import Path

import httpx
from livekit import api

from agenthire.voice.room_name_for import room_name_for

repository = Path(__file__).resolve().parents[2]


def start_process(arguments: list[str], folder: Path) -> subprocess.Popen:
    return subprocess.Popen(arguments, cwd=folder, env=os.environ.copy())


def wait_until(check, seconds: float, label: str):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        result = check()
        if result:
            return result
        time.sleep(1)
    raise TimeoutError(f"Timed out waiting for {label}")


async def voice_participants(project_id: str) -> list[str]:
    async with api.LiveKitAPI() as livekit:
        listing = await livekit.room.list_participants(api.ListParticipantsRequest(room=room_name_for(project_id)))
    return [participant.name for participant in listing.participants if participant.kind == api.ParticipantInfo.Kind.AGENT]


def three_agents_joined(project_id: str) -> list[str]:
    names = asyncio.run(voice_participants(project_id))
    return names if len(names) >= 3 else []


def main(application_path: str = "server.main:application") -> None:
    backend_url = os.environ["AGENTHIRE_BACKEND_URL"]
    port = backend_url.rsplit(":", 1)[-1].strip("/")
    voice_enabled = all(os.environ.get(name) for name in ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET", "GNANI_API_KEY"])
    processes = [start_process([sys.executable, "-m", "uvicorn", application_path, "--port", port], repository / "backend")]
    if voice_enabled:
        processes.append(start_process([sys.executable, "-m", "agenthire.voice.voice_worker", "start"], repository / "ai"))
    results: list[tuple[str, bool, str]] = []
    try:
        with httpx.Client(base_url=backend_url, timeout=120) as client:
            wait_until(lambda: is_up(client), 60, "the backend to start")
            brief = (repository / "samples" / "campus-event-brief.md").read_text()
            project_id = client.post("/briefs", data={"project_name": "Campus event sign-up app", "brief_text": brief}).json()["project_id"]
            progress = wait_until(lambda: waiting_or_failed(client, project_id), 300, "the team to be picked")
            team = [member["name"] for member in progress["team"]]
            results.append(("Azure OpenAI read the brief and ran trials", progress["phase"] == "waiting_for_approval", progress.get("problem") or f"team: {', '.join(team)}"))
            for candidate in progress["candidates"]:
                print(f"  {candidate['name']:<7} {candidate['status']:<11} {candidate['note']}")
            client.post(f"/projects/{project_id}/approval", json={"approved": True})
            join = client.post(f"/projects/{project_id}/session").json()
            if voice_enabled:
                agents = wait_until(lambda: three_agents_joined(project_id), 120, "three voice agents to join LiveKit")
                results.append(("LiveKit room has the three agents", True, ", ".join(agents)))
            session = wait_until(lambda: finished_session(client, project_id), 600, "the kickoff to finish")
            for turn in session["turns"]:
                print(f"  {turn['speaker_name']}: {turn['text']}")
            results.append(("Kickoff finished with sign-off", session["signed_off"], f"{len(session['turns'])} turns, {len(session['diagrams'])} diagrams"))
            results.append(("Whiteboard has architecture, class and ER diagrams", len(session["diagrams"]) == 3, ", ".join(diagram["title"] for diagram in session["diagrams"])))
            results.append(("Invite code created", bool(join["invite_code"]), join["invite_code"]))
            for kind, expected in [("impersonation", "blocked"), ("fake_reviews", "partly_got_through"), ("bad_work", "blocked")]:
                report = client.post(f"/attacks/{kind}").json()
                results.append((f"Attack: {kind}", report["verdict"] == expected, f"{report['verdict']}, reputation {report['reputation_before']} to {report['reputation_after']}"))
    finally:
        for process in processes:
            process.terminate()
    print()
    for label, passed, detail in results:
        print(f"{'PASS' if passed else 'FAIL'}  {label}: {detail}")
    if not voice_enabled:
        print("SKIP  Voice: set LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET and GNANI_API_KEY to check LiveKit and Gnani")
    sys.exit(0 if all(passed for label, passed, detail in results) else 1)


def is_up(client: httpx.Client) -> bool:
    try:
        client.get("/agents")
    except httpx.TransportError:
        return False
    return True


def waiting_or_failed(client: httpx.Client, project_id: str) -> dict | None:
    progress = client.get(f"/projects/{project_id}/hiring").json()
    return progress if progress["phase"] in ["waiting_for_approval", "failed"] else None


def finished_session(client: httpx.Client, project_id: str) -> dict | None:
    session = client.get(f"/projects/{project_id}/session").json()
    return session if session["finished"] else None


if __name__ == "__main__":
    main()
