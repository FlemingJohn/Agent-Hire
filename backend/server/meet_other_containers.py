import httpx
from pydantic import ValidationError

from server.container_identity import ContainerIdentity


def meet_other_containers(public_address: str):
    async def meet(identity: ContainerIdentity) -> ContainerIdentity | None:
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                reply = await client.post(public_address, json=identity.model_dump(), headers={"Connection": "close"})
            return ContainerIdentity.model_validate_json(reply.content)
        except (httpx.HTTPError, ValidationError):
            return None

    return meet
