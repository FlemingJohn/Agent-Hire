import httpx
from server.container_election import ContainerElection
from server.container_gate import ContainerGate
from server.container_identity import ContainerIdentity
from starlette.responses import PlainTextResponse


async def nobody(_: ContainerIdentity) -> None:
    return None


def gate() -> ContainerGate:
    mine = ContainerIdentity(container_id="mine", deployment_id="", started_at=2)
    return ContainerGate(PlainTextResponse("hello"), ContainerElection(mine, nobody, lambda: None, lambda: False, first_meetings=1, pause_seconds=0), "/api/container")


async def test_container_in_charge_answers():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(gate()), base_url="https://site") as client:
        assert (await client.get("/api/status")).text == "hello"


async def test_container_that_met_an_older_one_sends_visitors_away():
    older = {"container_id": "older", "deployment_id": "", "started_at": 1}
    guarded = gate()
    async with httpx.AsyncClient(transport=httpx.ASGITransport(guarded), base_url="https://site") as client:
        assert (await client.post("/api/container", json=older)).json()["container_id"] == "mine"
        reply = await client.get("/api/status")
        assert reply.status_code == 404
        assert reply.headers["X-AgentHire-Elsewhere"] == "yes"
    async with httpx.AsyncClient(transport=httpx.ASGITransport(guarded), base_url="http://127.0.0.1:8000") as inside:
        assert (await inside.get("/api/status")).text == "hello"
