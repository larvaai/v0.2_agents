from __future__ import annotations

"""Prompt wrapper for the temporary Tool Agent.

The name stays aligned with the target architecture, but this layer does not
execute tools yet. It only asks the LLM for a minimal JSON final action.
"""

from pathlib import Path

from llm import call_llm


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SYSTEM_PROMPT = PROJECT_ROOT / "prompts" / "system_prompt.md"


def run_tool_agent(user_prompt: str, retry_feedback: str | None = None) -> str:
    """Render messages for the LLM and optionally add JSON retry feedback."""

    system_prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    if retry_feedback:
        messages.append(
            {
                "role": "user",
                "content": (
                    "Your previous response was not valid Layer 2 JSON. "
                    f"Fix it and return only one JSON object. Error: {retry_feedback}"
                ),
            }
        )
    return call_llm(messages)
