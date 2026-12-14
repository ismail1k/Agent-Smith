import os
from src.utilities.interfaces import Console


class AgentSWEBench(Console):
    async def handle(self) -> None:
        self.argparse.add_argument("--output", required=False)
        print(os.getenv('API_URL'))


if __name__ == '__main__':
    AgentSWEBench("Agent SWE-bench")
