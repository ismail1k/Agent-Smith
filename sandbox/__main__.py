import sys
from pydantic import ValidationError

from src.utilities.interfaces import Console
from src.services.SBService import Sandbox, MCPClient
from src.resources.pydantics import SandboxConfig
from src.utilities.worker import load_config

import shlex
from fastmcp.client.transports import StdioTransport


class SandboxConsole(Console):
    def handle(self) -> None:
        self.argparse.add_argument("config", nargs="?", help="path to a JSON config file")
        self.argparse.add_argument("--mcp-server", help="URL of MCP Server")
        self.argparse.add_argument("--mcp-stdio", help="command to run the of MCP Server")
        args = self.argparse.parse_args()
        client = None
        
        if args.config is None:
            config = SandboxConfig()
        else:
            try:
                config = load_config(args.config)
            except FileNotFoundError:
                print("error: file not found", file=sys.stderr)
                sys.exit(2)
            except OSError:
                print("error: file can't be read",file=sys.stderr)
                sys.exit(2)
            except ValidationError as e:
                print(f"error: Invalid config file {args.config}':\n{e}", file=sys.stderr)
                sys.exit(2)

        if args.mcp_server:
            client = MCPClient(args.mcp_server)
        elif args.mcp_stdio:
            command, *new_args = shlex.split(args.mcp_stdio)
            transport = StdioTransport(command=command, args=new_args)
            client = MCPClient(source=transport)
        try:
            sandbox = Sandbox(config, client)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)
            sys.exit(2)
        try:
            while True:
                try:
                    code = input("Sandbox>>> ")
                except EOFError:
                    print()
                    sandbox.close()
                    break
                if code.strip() == "exit":
                    sandbox.close()
                    break
                print(sandbox.run(code), end="")
                if sandbox.answer is not None:
                    print(sandbox.answer)
        finally:
            sandbox.close()



if __name__ == '__main__':
    SandboxConsole("Sandbox REPL")
