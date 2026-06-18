# linkz — URL Shortener

[![Built with AI-DLC](https://img.shields.io/badge/Built%20with-AI--DLC-blue)](https://github.com/awslabs/aidlc-workflows)

A small local URL shortener. Paste a long URL, get a short code, and visiting the
code redirects to the original. Built with FastAPI + SQLite.

> 🤖 **Built with [AI-DLC](https://github.com/awslabs/aidlc-workflows)** (AI-Driven
> Development Life Cycle) — an adaptive, stage-gated workflow that took this project
> from requirements → design → code → tests. The full decision trail lives in
> [`aidlc-docs/`](aidlc-docs/).

## Features
- Shorten a URL via a web form
- Redirect `GET /<code>` → original URL (HTTP 302)
- Input validation (only `http`/`https` URLs accepted)
- Per-link visit counter
- Duplicate detection (re-submitting the same URL returns the existing code)

## Requirements
- Python 3.9+

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
uvicorn app.main:app --reload
```
Then open http://localhost:8000 in your browser.

The SQLite database file (`links.db`) is created automatically on first run.
Override its location with the `LINKZ_DB_PATH` environment variable.

## Test
```bash
pytest
```

## Project layout
```
app/
  config.py       # settings (code length, alphabet, db path)
  db.py           # SQLite connection + schema init
  models.py       # Link domain model
  repository.py   # data access layer
  service.py      # business logic (validation, code gen, dedup, resolve)
  main.py         # FastAPI app + routes
  templates/      # index, result, 404 pages
tests/            # unit + API tests
aidlc-docs/       # AI-DLC artifacts (requirements, plans, design, build & test)
```

## How it was built — AI-DLC

This project was developed using **[AI-DLC](https://github.com/awslabs/aidlc-workflows)**
(AI-Driven Development Life Cycle), a structured workflow that guides an AI agent
through requirements, design, and implementation with human approval gates at each
stage. Every decision is documented under [`aidlc-docs/`](aidlc-docs/):

- [`inception/requirements/`](aidlc-docs/inception/requirements/) — requirements & clarifying Q&A
- [`inception/plans/`](aidlc-docs/inception/plans/) — the execution plan (which stages ran and why)
- [`construction/url-shortener-service/functional-design/`](aidlc-docs/construction/url-shortener-service/functional-design/) — domain model & business rules
- [`construction/build-and-test/`](aidlc-docs/construction/build-and-test/) — build & test results
- [`audit.md`](aidlc-docs/audit.md) — full audit log of every step and approval
