# Integration / API Test Instructions

## Purpose
This is a single-unit application, so "integration" here means exercising the full
HTTP stack (routes → service → repository → SQLite) via FastAPI's `TestClient`.

## Test Scenarios (in `tests/test_api.py`)
| Scenario | Steps | Expected |
|---|---|---|
| Home page | `GET /` | 200, contains the shorten form |
| Create + redirect round-trip | `POST /shorten` then `GET /<code>` | 200 result page; 302 redirect to original URL |
| Invalid URL rejected | `POST /shorten` with `ftp://...` | 400, error message shown |
| Unknown code | `GET /doesnotexist` | 404 not-found page |
| Duplicate URL | `POST /shorten` twice with same URL | same code returned |

## Run API/Integration Tests
```bash
pytest tests/test_api.py -q
```
Each test uses an isolated temporary SQLite database (see `tests/conftest.py`), so no
external services or cleanup are required.

## Manual live smoke test (optional)
```bash
LINKZ_DB_PATH="$(mktemp -d)/smoke.db" uvicorn app.main:app --port 8137 &
curl -s -X POST http://localhost:8137/shorten -d "long_url=https://example.com/hello"
curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" http://localhost:8137/<code>
```
