from typing import List
from pydantic import BaseModel, Field


class SandboxConfig(BaseModel):
    """Configuration for the secure code execution sandbox.

    Uses an allowlist approach: only imports in authorized_imports are permitted.
    Everything else is blocked by default.
    """
    authorized_imports: List[str] = Field(default_factory=list, description="List of allowed import names (e.g., ['math', 'json', 're']). Glob patterns like 'math.*' are supported.")
    allowed_directories: List[str] = Field(default_factory=list, description="List of filesystem paths the sandbox can access (e.g., ['/testbed', '/tmp/agent'])")
    max_execution_time_seconds: int = Field(default=30, description="Maximum wall-clock time for a single sandbox execution before timeout")
    max_memory_mb: int = Field(default=512, description="Maximum memory in megabytes for sandbox execution")
