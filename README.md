# linkz — URL Shortener

A small local URL shortener. Paste a long URL, get a short code, and visiting the
code redirects to the original. Built with FastAPI + SQLite.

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
```
