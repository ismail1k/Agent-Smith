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

def XMLToolsConverter(tools: list) -> str:
    xml: str = ""
    for tool in tools:
        description: str = f' description="{tool.description.strip()}"' if tool.description else ""
        attributes: str = f'name="{tool.name}" title="{tool.title.strip()}"{description}'
        arguments: str = f''
        for key, value in tool.input_schema.get('properties').items():
            required: str = "1" if key in tool.input_schema.get('required', []) else '0'
            arguments += f'\n\t\t<argument name="{key}" type="{value.get("type")}" required="{required}">'
        if arguments:
            arguments += "\n\t"
        xml += f"\n\t<function {attributes}>{arguments}</function>"
    return f"{xml}\n"
