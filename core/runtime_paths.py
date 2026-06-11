from __future__ import annotations

"""Central runtime path definitions for local agent state."""

from pathlib import Path


# PROJECT_ROOT is derived from this file so commands can run from any cwd.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Runtime data belongs under var/ and should not be committed.
VAR_DIR = PROJECT_ROOT / "var"
WORKSPACE_DIR = VAR_DIR / "workspace"
AGENT_RUNS_DIR = VAR_DIR / "agent_runs"
TEST_RUNS_DIR = VAR_DIR / "test_runs"


def ensure_runtime_dirs() -> None:
    """Create runtime directories required by the CLI and future layers."""

    for path in (VAR_DIR, WORKSPACE_DIR, AGENT_RUNS_DIR, TEST_RUNS_DIR):
        path.mkdir(parents=True, exist_ok=True)
