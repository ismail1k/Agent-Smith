from fastmcp import FastMCP
from typing import Optional, Any

mcp = FastMCP("Toy")

@mcp.tool()
def add(a: int, b: int = 1) -> int:
    """ Add two numbers. """
    return a + b

@mcp.tool()
def hello(name: str):          # no "-> str"
    return "hi " + name


@mcp.tool()
def call_it(function: str):
    return "fn_" + function

@mcp.tool()
def reverse_string(name: str, new: Any) -> str:
    """ Reverse a string """
    return name[::-1]

@mcp.tool()
def nodoc(x: str) -> str:
    return x

@mcp.tool()
def opt(a: Optional[int] = None) -> str:
    """Optional number."""
    return "ok"


@mcp.tool()
def open_file(path: str) -> str:
    """ Open and read the content of the file """
    try:
        with open(path, 'r', encoding="utf-8") as f:
            data = f.read()
    except Exception as e:
        return f"error: {str(e)}"

    return data

mcp.run()
