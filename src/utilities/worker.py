import io
import contextlib
import traceback

import resource
import socket

from src.utilities.safe_builtins import builtins_safe
from src.resources.pydantics import SandboxConfig
from src.utilities.exceptions import FinalAnswerSignal



class BlockedSocket(socket.socket):
    def __init__(self, *args, **kwargs):
        raise PermissionError("Network access is disabled in the sandbox")


def load_config(path: str) -> SandboxConfig:
    with open(path, "r") as f:
        data = f.read()
    
    return SandboxConfig.model_validate_json(data)




def worker(conn, config: SandboxConfig, tool_names: dict[str, list[str]]):

    def blocked(*args, **kwargs) -> None:
        raise PermissionError("Network access is disabled in the sandbox")
    
    socket.socket = BlockedSocket
    socket.create_connection = blocked
    socket.getaddrinfo = blocked

    limit = config.max_memory_mb * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
    namespace = {"__builtins__": builtins_safe(config)}

    answer = None
    
    def final_answer(value: str):
        nonlocal answer 

        if answer is None:
            answer = value
        
        raise FinalAnswerSignal()
    

    def make_function(name, params):
        def wrapper(*args, **kwargs):
            if len(args) > len(params):
                raise TypeError(f"{name} take ({len(params)}) arguments but {len(args)} were given")
            data = dict(zip((params), args))
            for key, value in kwargs.items():
                data[key] = value
            conn.send(("call", (name, data)))
            status, value = conn.recv()
            if status == "error":
                raise RuntimeError(value)
            return value
        return wrapper

    for name, params in tool_names.items():
        namespace[name] = make_function(name, params)

    while True:

        buffer = io.StringIO()
        answer = None
        namespace['final_answer'] = final_answer
        
        try:
            code = conn.recv()
        except KeyboardInterrupt as e:
            conn.send(("stop", e))
            continue
    
        if code is None:
            break

        try:
            with contextlib.redirect_stdout(buffer):
                exec(code, namespace)
        
        except FinalAnswerSignal:
            pass
        
        except SystemExit as e:
            conn.send(("stop", e))
            continue
        
        except Exception as e:
            buffer.write(traceback.format_exc())
        
        conn.send(("done", (buffer.getvalue(), answer)))

