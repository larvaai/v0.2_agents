from __future__ import annotations

"""Developer quality gates for the current rebuild stage."""

import argparse
import compileall
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def run_quick() -> int:
    """Compile core modules and run deterministic unit tests."""

    # Keep this list explicit so new top-level runtime modules must be
    # deliberately added to the quick gate.
    paths = [
        PROJECT_ROOT / "main.py",
        PROJECT_ROOT / "llm.py",
        PROJECT_ROOT / "orchestrator.py",
        PROJECT_ROOT / "agents",
        PROJECT_ROOT / "core",
        PROJECT_ROOT / "tests",
        PROJECT_ROOT / "tools",
        PROJECT_ROOT / "run_dev_checks.py",
    ]
    ok = True
    for path in paths:
        if path.is_dir():
            ok = compileall.compile_dir(str(path), quiet=1) and ok
        else:
            ok = compileall.compile_file(str(path), quiet=1) and ok
    if not ok:
        return 1
    test_result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover"],
        cwd=PROJECT_ROOT,
        check=False,
    )
    if test_result.returncode != 0:
        return test_result.returncode
    print("quick checks passed")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Parse check flags and run the selected quality gate."""

    parser = argparse.ArgumentParser(description="Run local development checks.")
    parser.add_argument("--quick", action="store_true", help="Run fast compile checks.")
    parser.add_argument("--full", action="store_true", help="Run all available checks.")
    args = parser.parse_args(argv)

    if args.full:
        return run_quick()
    return run_quick()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
