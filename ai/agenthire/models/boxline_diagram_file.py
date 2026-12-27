from typing import Literal

from pydantic import BaseModel, Field, model_validator

from agenthire.models.boxline_connection import BoxlineConnection
from agenthire.models.boxline_item import BoxlineItem
from agenthire.models.diagram_kind import DiagramKind


class BoxlineDiagramFile(BaseModel):
    application: Literal["boxline"] = "boxline"
    version: Literal[1] = 1
    kind: DiagramKind
    items: list[BoxlineItem] = Field(min_length=1)
    connections: list[BoxlineConnection] = Field(default_factory=list)

    @model_validator(mode="after")
    def connections_join_known_items(self) -> "BoxlineDiagramFile":
        item_ids = {item.id for item in self.items}
        for connection in self.connections:
            if connection.source not in item_ids or connection.target not in item_ids:
                raise ValueError(f"Connection {connection.id} joins an item that is not on the diagram")
        return self
