# Progress Log - Layer 0/1/2 And Python Environment

Date: 2026-06-12.

## Summary

Đã khởi tạo repo rebuild tới mức có skeleton, CLI đọc prompt, môi trường Python
riêng trong repo, LLM adapter OpenAI-compatible trỏ tới LM Studio qua LAN, và
quick check chạy được.

## Completed

### Layer 0 - Repo Skeleton

Status: Done.

Files created:

- `README.md`
- `requirements.txt`
- `.gitignore`
- `core/__init__.py`
- `core/runtime_paths.py`
- `tests/__init__.py`
- `run_dev_checks.py`

Behavior:

- Runtime paths được khai báo ở `core/runtime_paths.py`.
- `.gitignore` bỏ qua `.venv/`, cache Python, `.pytest_cache/`, `.ruff_cache/`,
  và `var/`.
- `run_dev_checks.py --quick` compile các module chính và chạy unit tests.

### Layer 1 - CLI And Prompt Loader

Status: Done.

Files created:

- `main.py`
- `tools/__init__.py`
- `tools/prompt_loader.py`
- `prompts/system_prompt.md`
- `prompts/user_prompt.md`

Behavior:

- `main.py` nhận optional prompt path.
- Nếu không truyền prompt path, CLI đọc `prompts/user_prompt.md`.
- Prompt được đọc bằng UTF-8.

### Python Environment

Status: Done.

Environment:

```text
.venv
Python 3.9.6
openai 2.41.1
```

Commands used:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements.txt
```

Note:

- Máy hiện có `/usr/bin/python3` bản 3.9.6.
- Chưa thấy `python3.11`, `python3.12`, hoặc Homebrew trên PATH.

### Layer 2 - LLM Adapter

Status: Done.

Files created/updated:

- `llm.py`
- `agents/__init__.py`
- `agents/tool_agent.py`
- `orchestrator.py`
- `main.py`
- `requirements.txt`
- `tests/test_llm_config.py`
- `prompts/system_prompt.md`

Current `.env.example` shape:

```text
LLM_BASE_URL=http://<your-lan-llm-host>:1234/v1
LLM_API_KEY=<your-local-llm-api-key>
LLM_MODEL=<your-model-name>
LLM_TIMEOUT=60
LLM_MAX_TOKENS=2048
```

Env overrides:

- `LLM_BASE_URL`
- `LLM_API_KEY`
- `LLM_MODEL`
- `LLM_TIMEOUT`
- `LLM_MAX_TOKENS`

Behavior:

- `llm.py` wraps OpenAI-compatible chat completions.
- Real local endpoint/API key/model values are loaded from ignored `.env`.
- `agents/tool_agent.py` renders system/user messages.
- `orchestrator.py` supports `action=final` only at this stage.
- Invalid JSON gets one retry.
- Missing dependency or connection failure returns structured final JSON with
  `finish_reason="dependency_failure"`.

## Verification

Commands:

```bash
.venv/bin/python --version
.venv/bin/python -c "import openai; print(openai.__version__)"
.venv/bin/python run_dev_checks.py --quick
LLM_TIMEOUT=10 .venv/bin/python main.py prompts/user_prompt.md
```

Observed:

```text
Python 3.9.6
openai 2.41.1
Ran 3 tests in 0.001s
OK
quick checks passed
```

Current LAN LLM smoke result: ok. Endpoint returned valid `action="final"`
JSON.

## Blockers

- None for Layer 2.

## Next Steps

1. Add mocked invalid-JSON retry tests for Layer 3.
2. Add event logging layer.
3. Keep progress notes in `docs/implementation_progress/`.
