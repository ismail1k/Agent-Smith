# Agent Smith

Autonomous reasoning, code generation, and execution.



## Sandbox

```bash
uv run sandbox
uv run sandbox sandbox_template.json

# mcp call with stdio call
uv run sandbox --mcp-stdio "python mcp_tools_mbpp.py" sandbox_template.json


uv run sandbox --mcp-stdio "python mcp_tools_swebench.py" sandbox_template.json
```

```bash

# call http with flag

uv run python mcp_tools_mbpp.py -http


```
