from __future__ import annotations

"""CLI entrypoint for the current rebuild stage."""

import json
import sys
from pathlib import Path

from core.runtime_paths import ensure_runtime_dirs
from orchestrator import run_orchestrator
from tools.prompt_loader import read_user_prompt


def main(argv: list[str] | None = None) -> int:
    """Read a prompt, run the orchestrator, and print one JSON result."""

    args = list(sys.argv[1:] if argv is None else argv)
    prompt_path = Path(args[0]) if args else None

    ensure_runtime_dirs()
    prompt = read_user_prompt(prompt_path)
    result = run_orchestrator(prompt)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
