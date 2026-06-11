from __future__ import annotations

"""Prompt loading helpers for CLI entrypoints."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_USER_PROMPT = PROJECT_ROOT / "prompts" / "user_prompt.md"


def read_user_prompt(path: str | Path | None = None) -> str:
    """Read a UTF-8 user prompt from an explicit path or the default prompt."""

    prompt_path = Path(path) if path is not None else DEFAULT_USER_PROMPT
    if not prompt_path.is_absolute():
        prompt_path = PROJECT_ROOT / prompt_path
    return prompt_path.read_text(encoding="utf-8")
