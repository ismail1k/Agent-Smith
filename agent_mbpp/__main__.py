from src.utilities.interfaces import Console
from src.utilities.helpers import template, loadJSONFile, Stringer
from src.services import LLMService, MCPClient


class AgentMBPP(Console):
    async def handle(self) -> None:
        self.argparse.add_argument('--task-file', required=True)
        self.argparse.add_argument('--output', required=False)
        args = self.argparse.parse_args()
        mcp = MCPClient()
        llm = LLMService()
        canvas = Stringer()

        task = loadJSONFile(args.task_file)
        task_definition = task.get('task_definition')
        function_definition = task.get('function_definition')
        test_list = task.get('test_list')

        completions: list = []
        completions.append({'role': "system", 'content': template('SYSTEM_PROMPT', agent_name="Smith")})
        completions.append({'role': "user", 'content': f"{task_definition}\nfunction_definition: {function_definition}"})
        for word in llm.completion(completions):
            print(word, flush=True, end="")
            canvas.append(word)
        print(await mcp.call('run_tests', code=canvas.extractPythonBlock(), test_list=test_list))


if __name__ == '__main__':
    AgentMBPP("Agent MBPP")
