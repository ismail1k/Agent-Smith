from src.utilities.interfaces import Console


class AgentMBPP(Console):
    async def handle(self) -> None:
        self.argparse.add_argument('--task-file', required=True)
        self.argparse.add_argument('--output', required=False)
        args = self.argparse.parse_args()
        while True:
            pass


if __name__ == '__main__':
    AgentMBPP("Agent MBPP")
