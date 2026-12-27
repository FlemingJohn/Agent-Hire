from pydantic import Field

from agenthire.models.boxline_diagram_file import BoxlineDiagramFile
from agenthire.models.whiteboard_view import WhiteboardView
from agenthire.tools.signed_tool_request import SignedToolRequest


class DrawDiagramRequest(SignedToolRequest):
    view: WhiteboardView
    title: str = Field(min_length=3, max_length=60)
    file: BoxlineDiagramFile
