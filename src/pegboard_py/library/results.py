"""
Result data classes for tool invocations.
Defines the value objects returned by the library after a tool has run
against one or more files.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class ToolResult:
    """
    Immutable result of a single tool invocation. Captures everything a caller needs to assess
    a tool run: which tool ran in which mode, over which files, what it printed, how long it took,
    and whether it succeeded (exit_code == 0) or not.
    """

    tool_name: str
    mode_name: str
    exit_code: int
    stdout: str
    stderr: str
    duration_seconds: float
    files: tuple[Path, ...]

    def __post_init__(self) -> None:
        if self.duration_seconds < 0:
            raise ValueError(f"duration_seconds must be non-negative, got {self.duration_seconds}")
