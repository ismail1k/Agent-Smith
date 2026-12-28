import asyncio
from src.services import MCPClient


def make_function(client, tool):

    def wrapper(**kwargs):
        asyncio.run(client.run(**kwargs))
    
    return wrapper


def parse_tool(tool) -> str:
    parts = []
    parts.append(f"{tool.name}(")
    required = tool.input_schema.get("required", [])
    params = []
    for param, info in tool.input_schema.get("properties", {}).items():
        typhint = info.get("type")
        if param in required:
            params.append(f"{param}: {typhint}")
        else:
            params.append(f"{param}: {typhint} (optional)")
    parts.append(", ".join(params))
    parts.append(')')
    return "".join(parts)


def main():
    client = MCPClient()
    tools = asyncio.run(client.discover())
    prototype = []
    for tool in tools:
        content = parse_tool(tool)
        print(tool.description)
        
    print(content)        

main()