# Implementation Progress Index

## Mục Đích

Thư mục này ghi lại tiến độ triển khai thực tế của repo rebuild.

Quy ước từ giờ trở đi:

- Làm được stage/layer nào thì cập nhật vào đây.
- Mỗi entry phải ghi file đã tạo/sửa, lệnh đã chạy, kết quả, và blocker nếu có.
- Docs kiến trúc/roadmap vẫn giữ vai trò định hướng; progress folder là nhật ký
  trạng thái thực thi.

## Current Status

Last updated: 2026-06-12.

| Area | Status | Evidence |
|---|---|---|
| Layer 0 - Repo Skeleton | Done | `README.md`, `requirements.txt`, `.gitignore`, `core/runtime_paths.py`, `tests/`, `run_dev_checks.py` |
| Layer 1 - CLI And Prompt Loader | Done | `main.py`, `tools/prompt_loader.py`, `prompts/user_prompt.md`, `prompts/system_prompt.md` |
| Python environment | Done | `.venv` created with Python 3.9.6; `openai 2.41.1` installed |
| Layer 2 - LLM Adapter | Done | `llm.py`, `agents/tool_agent.py`, `orchestrator.py`, `tests/test_llm_config.py`; real LAN smoke passed |
| Layer 3 - JSON-Only Single-Agent Loop | Started | `orchestrator.py` parses `action=final` and retries invalid JSON once |
| Code documentation comments | Done | English comments/docstrings added to functional Python files |
| Secret-safe local config | Done | Real LLM URL/key/model moved to ignored `.env`; `.env.example` committed |

## Logs

1. `2026-06-12_LAYER_0_2_ENV_LLM_VI.md` - skeleton, CLI, venv, LLM adapter.
2. `2026-06-12_CODE_COMMENTS_AND_LLM_SMOKE_VI.md` - English code comments and real LAN smoke.
3. `2026-06-12_SECRET_SAFE_ENV_CONFIG_VI.md` - moved local LLM config to ignored `.env`.
