from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from server.container_election import ContainerElection
from server.container_identity import ContainerIdentity


class ContainerGate:
    def __init__(self, application: ASGIApp, election: ContainerElection, meeting_path: str) -> None:
        self.application = application
        self.election = election
        self.meeting_path = meeting_path

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or Request(scope).url.hostname == "127.0.0.1":
            await self.application(scope, receive, send)
            return
        self.election.start()
        if scope["path"] == self.meeting_path:
            self.election.meet(ContainerIdentity.model_validate_json(await Request(scope, receive).body()))
            await JSONResponse(self.election.identity.model_dump())(scope, receive, send)
            return
        self.election.note_visit()
        await self.election.decided.wait()
        if self.election.has_stepped_down:
            reply = JSONResponse({"detail": "Another container is in charge"}, status_code=404, headers={"X-AgentHire-Elsewhere": "yes"})
            await reply(scope, receive, send)
            return
        await self.application(scope, receive, send)
