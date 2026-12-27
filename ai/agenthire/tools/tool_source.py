from typing import Protocol

from langchain_core.tools import BaseTool


class ToolSource(Protocol):
    async def tools(self) -> list[BaseTool]: ...
