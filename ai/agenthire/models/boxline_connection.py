from pydantic import BaseModel, ConfigDict, Field

from agenthire.models.class_line_type import ClassLineType
from agenthire.models.table_line_end import TableLineEnd


class BoxlineConnection(BaseModel):
    model_config = ConfigDict(populate_by_name=True, serialize_by_alias=True)

    id: str
    source: str = Field(alias="from")
    target: str = Field(alias="to")
    class_line_type: ClassLineType = Field(default=ClassLineType.ASSOCIATION, alias="classLineType")
    start_label: str = Field(default="", alias="startLabel")
    middle_label: str = Field(default="", alias="middleLabel")
    end_label: str = Field(default="", alias="endLabel")
    start_end: TableLineEnd = Field(default=TableLineEnd.ONE, alias="startEnd")
    end_end: TableLineEnd = Field(default=TableLineEnd.MANY, alias="endEnd")
