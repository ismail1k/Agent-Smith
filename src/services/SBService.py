import sys
import asyncio

import threading

from pydantic import ValidationError

import multiprocessing

from src.utilities.safe_builtins import find_violations

from src.utilities.worker import worker, load_config

from src.resources.pydantics import SandboxConfig

from src.utilities.interfaces import Service

from src.services import MCPClient


class Sandbox(Service):
    def __init__(self, config : SandboxConfig | None = None, client: MCPClient| None = None) -> None:
        self.config = config if config else SandboxConfig()
        self.answer = None
        self.client = client
        
        if self.client:
            self.loop = asyncio.new_event_loop()
            self.tools = self.loop.run_until_complete(self.client.discover())
            self.tool_names = {tool.name: self._get_param(tool) for tool in self.tools}
            
        else:
            self.tools = []
            self.tool_names = {}
        self._start_worker()

    def _start_worker(self) -> None:
        self.conn, child_conn = multiprocessing.Pipe()
        self.process = multiprocessing.Process(target=worker, args=(child_conn, self.config, self.tool_names), daemon=True)
        self.process.start()
    

    def run(self, code: str) -> str:
        """ """
        self.answer = None
        try:
            problems = find_violations(code)
        except SyntaxError as e:
            return f"SyntaxError on line {e.lineno}: {e.msg}\n"
        
        if problems:
            return "Code rejected by the sandbox:\n" + "\n".join(problems) + "\n"
        
        try:
            self.conn.send(code)
            while self.conn.poll(self.config.max_execution_time_seconds):
                kind, data = self.conn.recv()
                
                if kind == "done":
                    output, self.answer = data
                    return output
                
                elif kind == "call":
                    name, kwargs = data
                    try:
                        result = self.loop.run_until_complete(self.client.call(name, **kwargs))
                        self.conn.send(("ok", result))                  
                    except Exception as e:
                        self.conn.send(("error", str(e)))
                
                elif kind == "stop":
                    raise data
        
        except (BrokenPipeError, EOFError):
            self.process.join()
            self._start_worker()
            return "The sandbox process crashed and was restarted; all variables were lost.\n"
        
        self.process.kill()
        self.process.join()
        self._start_worker()
        return f"Execution timed out after {self.config.max_execution_time_seconds} s; the sandbox was restarted and all variables were lost.\n"
    
    def _parse_tool(self, tool) -> str:
        parts = []
        parts.append(f"{tool.name}(")
        required = tool.input_schema.get("required", [])
        params = []
        for param, info in tool.input_schema.get("properties", {}).items():
            typehint = info.get("type")
            if not typehint:
                new_info = info.get("anyOf", [])
                typehint = " | ".join(new.get("type", "any") for new in new_info) or "any"
            if param in required:
                params.append(f"{param}: {typehint}")
            else:
                params.append(f"{param}: {typehint} (optional)")
        parts.append(", ".join(params))
        parts.append(')')
        return "".join(parts)

    def _get_param(self, tool) -> list[str]:
        params = []
        for param, _ in tool.input_schema.get("properties", {}).items():
            params.append(param)
        return params

    def manual(self) -> str:
        all_tools = ["final_answer(answer: string)\n\tSubmit your final answer and finish the task.\n"]
        for tool in self.tools:
            
            prototype = self._parse_tool(tool)

            description = tool.description
            if description:
                docs = f"{prototype}\n\t{description}\n"
            else:
                docs = f"{prototype}\n"
            all_tools.append(docs)
            
        return "".join(all_tools)


    def close(self) -> None:
        self.conn.send(None)
        self.process.join()
        if self.client:
            self.loop.run_until_complete(self.client.client.close())
            self.loop.close()

