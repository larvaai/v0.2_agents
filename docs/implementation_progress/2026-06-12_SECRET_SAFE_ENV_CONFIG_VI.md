# Progress Log - Secret-Safe Env Config

Date: 2026-06-12.

## Summary

Đã chuyển URL LAN, API key placeholder thực tế, và model local ra khỏi source
code/docs commit được. Runtime hiện đọc cấu hình từ `.env` hoặc process env,
còn `.env.example` là template an toàn để commit.

## Completed

Files updated:

- `.gitignore`
- `.env`
- `.env.example`
- `llm.py`
- `tests/test_llm_config.py`
- `README.md`
- `docs/02_ARCHITECTURE_VI.md`
- `docs/04_PRD_VI.md`
- `docs/08_IMPLEMENTATION_LAYERS_VI.md`
- `docs/13_REBUILD_PLAYBOOK_VI.md`
- `docs/implementation_progress/00_PROGRESS_INDEX_VI.md`

Security behavior:

- `.env` is ignored by git.
- `.env.example` is safe to commit and contains placeholders only.
- `llm.py` no longer hard-codes local endpoint, API key, or model values.
- LLM error messages no longer echo the configured base URL or model name.
- Environment variables still override `.env` values.

## Verification

Commands:

```bash
.venv/bin/python run_dev_checks.py --quick
LLM_TIMEOUT=20 .venv/bin/python main.py prompts/user_prompt.md
rg -n "192\\.168|<real-api-key>|<real-model-name>" . -g '!/.venv/**' -g '!__pycache__/**' -g '!.env'
```

Expected:

- Quick checks pass.
- Real LLM smoke still returns valid final JSON when `.env` is present.
- Secret scan only sees safe placeholders such as `<your-model-name>`, not
  the real URL/key/model values.

