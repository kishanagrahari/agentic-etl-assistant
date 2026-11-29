# Agentic ETL Assistant

A learning project that starts with **LLM-based analysis of synthetic ETL logs** and grows into a **tool-using diagnostic agent**. Day 1 is deliberately *not yet autonomous*: it reads a selected local file and asks an LLM to diagnose it.

## Where are the logs from?

`data/logs/` contains three **synthetic, deliberately constructed** failure examples with known root causes:

- `missing_file.log` — an input path does not exist
- `schema_mismatch.log` — a source value cannot be parsed as an integer
- `duplicate_key.log` — a duplicate transaction ID violates a uniqueness constraint

These are **not real production logs**. Later we can generate logs from a real local ETL pipeline, and only then optionally add sanitized Spark/Airflow logs. Never commit private customer data, credentials, or confidential logs.

## Run on macOS (zsh)

```bash
cd agentic-etl-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Open `.env` locally and replace `your_key_here` with your OpenAI API key. Never commit `.env`.

```bash
python -m pytest -q
python -m src.analyze --file missing_file.log
python -m src.analyze --file schema_mismatch.log
```

OpenAI requests cost money. Check API usage and pricing. The default is `gpt-5-mini`; change `OPENAI_MODEL` in your local `.env` if needed.

## First interview talking points

- We created labeled synthetic errors so we have an expected root cause for each case.
- The prototype uses an LLM to produce a diagnosis; it does not yet call tools or perform fixes.
- File access is restricted to the test log directory; no write or production permissions are provided.
- Future phases: structured diagnostic tools, SQLite read-only checks, RAG, agent orchestration, evaluations, API packaging.

## Security

- Never commit `.env`, API keys, private customer data, or confidential logs.
- No production database access or automatic remediation is granted.
