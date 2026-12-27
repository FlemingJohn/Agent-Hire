from langchain_core.tools import BaseTool
from langchain_mcp_adapters.client import MultiServerMCPClient


class McpToolSource:
    def __init__(self, server_url: str) -> None:
        self.client = MultiServerMCPClient({"agenthire": {"transport": "streamable_http", "url": server_url}})
        self.loaded: list[BaseTool] = []

    async def tools(self) -> list[BaseTool]:
        if not self.loaded:
            self.loaded = await self.client.get_tools()
        return self.loaded
