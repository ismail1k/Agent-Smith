from fastmcp import FastMCP


mcp = FastMCP("Toy")

@mcp.tool()
def add(a: int, b: int = 1) -> int:
    """ Add two numbers. """
    return a + b


@mcp.tool()
def reverse_string(name: str) -> str:
    return name[::-1]


mcp.run()
