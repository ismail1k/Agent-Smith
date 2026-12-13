import re
import json


def template(name: str, **kwargs) -> str:
    with open(f"src/resources/templates/{name}.md") as file:
        content: str = file.read()
        for key, value in kwargs.items():
            content = re.sub(
                r"\{\{\s*" + re.escape(key) + r"\s*\}\}",
                lambda _: str(value),
                content
            )
        return content

def loadJSONFile(filepath: str) -> dict:
    with open(filepath) as file:
        return json.load(file)

def extractPythonBlock(string: str) -> str | None:
    try:
        match = re.search(r"```python\s*\n(.*?)```", string, re.DOTALL)
    except Exception:
        match = None
    if not match:
        return None
    return match.group(1)

