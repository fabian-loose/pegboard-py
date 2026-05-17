"""Tests for the ToolResult-DTO."""

from pathlib import Path

import pytest

from pegboard_py.library.results import ToolResult


def test_tool_result_saves_all_fields() -> None:
    """ToolResult holds all passed values unchanged."""
    result = ToolResult(
        tool_name="ruff",
        mode_name="check",
        exit_code=0,
        stdout="all good",
        stderr="",
        duration_seconds=1.23,
        files=(Path("foo.py"), Path("bar.py")),
    )

    assert result.tool_name == "ruff"
    assert result.mode_name == "check"
    assert result.exit_code == 0
    assert result.stdout == "all good"
    assert result.stderr == ""
    assert result.duration_seconds == pytest.approx(expected=1.23)
    assert result.files == (Path("foo.py"), Path("bar.py"))


def test_tool_result_rejects_negative_duration() -> None:
    """A negative duration is a programming error and should be noticed early."""
    with pytest.raises(expected_exception=ValueError, match="duration_seconds"):
        ToolResult(
            tool_name="ruff",
            mode_name="check",
            exit_code=0,
            stdout="",
            stderr="",
            duration_seconds=-0.5,
            files=(),
        )


def test_tool_result_is_immutable() -> None:
    """Fields may not be changed after generation."""
    result = ToolResult(
        tool_name="ruff",
        mode_name="check",
        exit_code=0,
        stdout="",
        stderr="",
        duration_seconds=0.0,
        files=(),
    )

    with pytest.raises(expected_exception=AttributeError):
        result.exit_code = 1  # ty:ignore[invalid-assignment]
