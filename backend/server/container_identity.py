from pydantic import BaseModel


class ContainerIdentity(BaseModel):
    container_id: str
    deployment_id: str
    started_at: float

    def gives_way_to(self, other: "ContainerIdentity") -> bool:
        if other.container_id == self.container_id or other.deployment_id != self.deployment_id:
            return False
        return (other.started_at, other.container_id) < (self.started_at, self.container_id)
