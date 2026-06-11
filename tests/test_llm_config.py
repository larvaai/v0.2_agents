from __future__ import annotations

"""Deterministic tests for LLM config and the minimal JSON parser."""

import os
import unittest
from pathlib import Path
from unittest.mock import patch

from llm import LLMConfig, load_env_file
from orchestrator import _parse_agent_action


class LLMConfigTests(unittest.TestCase):
    """Verify LLM defaults and environment overrides without network calls."""

    def test_defaults_do_not_expose_local_llm_details(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            config = LLMConfig.from_env(load_dotenv=False)

        self.assertEqual(config.base_url, "")
        self.assertEqual(config.api_key, "")
        self.assertEqual(config.model, "")

    def test_env_overrides_defaults(self) -> None:
        with patch.dict(
            os.environ,
            {
                "LLM_BASE_URL": "http://example.test/v1",
                "LLM_API_KEY": "test-key",
                "LLM_MODEL": "test-model",
                "LLM_TIMEOUT": "3",
                "LLM_MAX_TOKENS": "99",
            },
            clear=True,
        ):
            config = LLMConfig.from_env(load_dotenv=False)

        self.assertEqual(config.base_url, "http://example.test/v1")
        self.assertEqual(config.api_key, "test-key")
        self.assertEqual(config.model, "test-model")
        self.assertEqual(config.timeout, 3.0)
        self.assertEqual(config.max_tokens, 99)

    def test_load_env_file_reads_simple_key_values(self) -> None:
        values = load_env_file(Path(".env.example"))

        self.assertIn("LLM_BASE_URL", values)
        self.assertIn("LLM_API_KEY", values)
        self.assertIn("LLM_MODEL", values)


class OrchestratorParseTests(unittest.TestCase):
    """Verify the current Layer 2/3 final-action parser contract."""

    def test_parse_final_json(self) -> None:
        parsed = _parse_agent_action(
            '{"action": "final", "finish_reason": "answered", "message": "ok"}'
        )

        self.assertEqual(parsed["action"], "final")
        self.assertEqual(parsed["message"], "ok")


if __name__ == "__main__":
    unittest.main()
