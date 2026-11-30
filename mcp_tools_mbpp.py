import sys
import subprocess
from fastmcp.tools import tool
from src.services import MCPServer


@tool()
def run_tests(code: str, test_list: list[str]) -> str:
    output = []
    process = subprocess.run([sys.executable, "-c", f"{code}\n\n{"\n".join(test_list)}"], capture_output=True)
    if process.stdout:
        output.append(f"stdout: {process.stdout.strip()}")
    if process.stderr:
        output.append(f"stderr: {process.stderr.strip()}")
    return "\n".join(output)


if __name__ == "__main__":
    server = MCPServer("MBPP Tools")
    server.add_tool(run_tests)
    server.http()
