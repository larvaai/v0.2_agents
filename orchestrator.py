from __future__ import annotations

"""Layer 2/3 orchestration loop for JSON final responses.

At this stage the orchestrator only accepts `action="final"`. Tool execution,
JsonGate, event logs, and finish gates will be added in later layers.
"""

import json
from typing import Any

from agents.tool_agent import run_tool_agent
from llm import LLMError


MAX_PARSE_ATTEMPTS = 2


def _parse_agent_action(raw_content: str) -> dict[str, Any]:
    """Parse and validate the minimal agent action contract for this layer."""

    parsed = json.loads(raw_content)
    if not isinstance(parsed, dict):
        raise ValueError("agent output must be one JSON object")
    action = parsed.get("action")
    if action != "final":
        raise ValueError("Layer 2 only supports action='final'")
    if not isinstance(parsed.get("message"), str):
        raise ValueError("final action requires string field 'message'")
    return parsed


def run_orchestrator(user_prompt: str) -> dict[str, Any]:
    """Run the current single-agent loop and return a structured final action."""

    retry_feedback: str | None = None
    last_raw = ""
    for _ in range(MAX_PARSE_ATTEMPTS):
        try:
            last_raw = run_tool_agent(user_prompt, retry_feedback=retry_feedback)
        except LLMError as exc:
            return {
                "action": "final",
                "finish_reason": "dependency_failure",
                "message": str(exc),
            }

        try:
            return _parse_agent_action(last_raw)
        except (json.JSONDecodeError, ValueError) as exc:
            retry_feedback = str(exc)

    return {
        "action": "final",
        "finish_reason": "blocker",
        "message": "LLM did not return valid Layer 2 final JSON.",
        "raw_response": last_raw,
        "error": retry_feedback,
    }
