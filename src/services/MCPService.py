from abc import ABC
from typing import Any, Callable
from fastmcp import FastMCP, Client
from src.utilities.interfaces import Service


class MCPService(ABC):
    def __init__(self, server: FastMCP) -> None:
        pass


class MCPServer(Service, MCPService):
    def __init__(self, title: str = "MyMCP") -> None:
        super().__init__()
        self.__server = FastMCP(title)

    def http(self, host: str = "0.0.0.0", port: int = 9000) -> None:
        self.__server.run(transport="http", host=host, port=port)

    def stdio(self) -> None:
        self.__server.run()

    def add_tool(self, tool: Callable) -> None:
        self.__server.add_tool(tool)


class MCPClient(Service, MCPService):
    #def __init__(self, host: str = "0.0.0.0", port: int = 9000) -> None:
    #    servers: dict = {"tools": {"url": f"http://{host}:{port}/mcp"}}
    #    self.client = Client({"mcpServers": servers})

    def __init__(self, source: str="http://0.0.0.0:9000/mcp") -> None:
        self.client = Client(source)

    async def discover(self) -> Any:
        async with self.client:
            return await self.client.list_tools()

    async def call(self, function: str, /, **kwargs) -> None:
        arguments: dict = {}
        for key, value in kwargs.items():
            arguments.update({key: value})
        async with self.client:
            response = await self.client.call_tool(function, arguments)
            if response.data is None and response.content:
                return "\n".join(block.text for block in response.content if block.type == "text")
            return response.data

