from pydantic import BaseModel

from agenthire.models.boxline_diagram_file import BoxlineDiagramFile
from agenthire.models.whiteboard_view import WhiteboardView


class WhiteboardDiagram(BaseModel):
    view: WhiteboardView
    title: str
    drawn_by: str
    checked_by: str = ""
    file: BoxlineDiagramFile
