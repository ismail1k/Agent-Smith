import sys
import subprocess
from fastmcp.tools import tool
from src.services import MCPServer


@tool()
def run_tests(code: str, test_list: list[str]) -> str:
    """ Execute the code and test"""
    output = []
    test_cases = "\n".join(test_list)
    process = subprocess.run([sys.executable, "-c", f"{code}\n\n{test_cases}"], capture_output=True)
    output.append(f"stdout: {process.stdout.strip()}")
    output.append(f"stderr: {process.stderr.strip()}")
    return "\n".join(output)


if __name__ == "__main__":
    server = MCPServer("MBPP Tools")
    server.add_tool(run_tests)
    if "--http" in sys.argv:
        server.http()
    else:
        server.stdio()
