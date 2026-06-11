# v0.2 Agents

Local-first coding-agent rebuild workspace.

This repo is currently implementing the rebuild plan documented in `docs/`.
The first runnable stage provides a minimal CLI, prompt loader, runtime paths,
and compile check.

## Quick Start

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
.venv/bin/python main.py prompts/user_prompt.md
.venv/bin/python run_dev_checks.py --quick
```

If you are not using the repo venv:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
python3 main.py prompts/user_prompt.md
python3 run_dev_checks.py --quick
```

## Local LLM

Copy the template and keep real endpoint/key/model values in `.env`:

```bash
cp .env.example .env
```

`.env` is ignored by git. The committed template uses placeholders:

```text
LLM_BASE_URL=http://<your-lan-llm-host>:1234/v1
LLM_API_KEY=<your-local-llm-api-key>
LLM_MODEL=<your-model-name>
```

Override these with environment variables when needed.

Current local environment:

- `.venv` created with system Python 3.9.6.
- `openai 2.41.1` installed.
- Real LAN LLM smoke succeeds from this machine with the default endpoint.
