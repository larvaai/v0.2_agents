from __future__ import annotations

"""OpenAI-compatible LLM adapter for the local agent runtime.

This module is intentionally small: it owns provider configuration and the raw
chat-completions call, while orchestration, JSON validation, and tool policy
stay in higher layers.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Sequence


# Configuration defaults are intentionally non-sensitive. Real endpoint,
# key, and model values belong in `.env` or process environment variables.
PROJECT_ROOT = Path(__file__).resolve().parent
ENV_FILE = PROJECT_ROOT / ".env"
DEFAULT_BASE_URL = ""
DEFAULT_API_KEY = ""
DEFAULT_MODEL = ""
DEFAULT_TIMEOUT_SECONDS = 60.0
DEFAULT_MAX_TOKENS = 2048


class LLMError(RuntimeError):
    """Raised when the local OpenAI-compatible LLM call cannot complete."""


@dataclass(frozen=True)
class LLMConfig:
    """Runtime configuration for one OpenAI-compatible chat client."""

    base_url: str
    api_key: str
    model: str
    timeout: float
    max_tokens: int

    @classmethod
    def from_env(cls, *, load_dotenv: bool = True) -> "LLMConfig":
        """Build config from `.env` and environment variables.

        Process environment variables win over `.env` values so shell overrides
        remain easy during local smoke tests and CI.
        """

        dotenv_values = load_env_file(ENV_FILE) if load_dotenv else {}

        return cls(
            base_url=_env_value("LLM_BASE_URL", dotenv_values, DEFAULT_BASE_URL),
            api_key=_env_value("LLM_API_KEY", dotenv_values, DEFAULT_API_KEY),
            model=_env_value("LLM_MODEL", dotenv_values, DEFAULT_MODEL),
            timeout=float(
                _env_value("LLM_TIMEOUT", dotenv_values, str(DEFAULT_TIMEOUT_SECONDS))
            ),
            max_tokens=int(
                _env_value("LLM_MAX_TOKENS", dotenv_values, str(DEFAULT_MAX_TOKENS))
            ),
        )


def load_env_file(path: Path) -> dict[str, str]:
    """Read simple KEY=VALUE pairs from a local dotenv file.

    This avoids adding a dotenv dependency while still keeping sensitive local
    configuration out of source-controlled Python files.
    """

    if not path.exists():
        return {}

    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def _env_value(key: str, dotenv_values: dict[str, str], default: str) -> str:
    """Resolve one config value with environment-over-dotenv precedence."""

    return os.getenv(key) or dotenv_values.get(key) or default


def call_llm(
    messages: Sequence[Mapping[str, str]],
    *,
    temperature: float = 0.7,
    config: LLMConfig | None = None,
) -> str:
    """Call the configured chat-completions API and return message text.

    The OpenAI package is imported lazily so unit tests and basic CLI checks can
    still run in a fresh environment and report a structured dependency error.
    """

    active_config = config or LLMConfig.from_env()
    if not active_config.base_url or not active_config.api_key or not active_config.model:
        raise LLMError(
            "LLM configuration is incomplete. Create `.env` from `.env.example` "
            "and set LLM_BASE_URL, LLM_API_KEY, and LLM_MODEL."
        )

    try:
        from openai import OpenAI
    except ModuleNotFoundError as exc:
        raise LLMError(
            "Missing dependency: openai. Install with "
            "`python3 -m pip install -r requirements.txt`."
        ) from exc

    try:
        client = OpenAI(
            base_url=active_config.base_url,
            api_key=active_config.api_key,
            timeout=active_config.timeout,
        )
        response = client.chat.completions.create(
            model=active_config.model,
            messages=list(messages),
            temperature=temperature,
            max_tokens=active_config.max_tokens,
        )
    except Exception as exc:
        raise LLMError(
            "LLM call failed for the configured model/base URL. "
            f"Provider error: {exc}"
        ) from exc

    content = response.choices[0].message.content
    if not content:
        raise LLMError("LLM returned empty content for the configured model.")
    return content
