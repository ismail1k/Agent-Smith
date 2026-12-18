from src.utilities.interfaces import Console
from src.services.SBService import Sandbox
from src.resources.pydantics import SandboxConfig
from src.utilities.worker import load_config

class SandboxConsole(Console):
    async def handle(self) -> None:
        self.argparse.add_argument("config", nargs="?", help="path to a JSON config file")
        args = self.argparse.parse_args()
        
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

        
        sandbox = Sandbox(config)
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



if __name__ == '__main__':
    SandboxConsole("Sandbox REPL")
