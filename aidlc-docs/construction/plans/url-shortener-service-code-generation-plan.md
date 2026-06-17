# Code Generation Plan — url-shortener-service

## Unit Context
- **Unit**: url-shortener-service (single unit, greenfield)
- **Stack**: Python 3 + FastAPI, Jinja2 templates, SQLite (stdlib `sqlite3`)
- **Run target**: local machine (Uvicorn)
- **Dependencies on other units**: none
- **Entities owned**: `Link` (see functional design)
- **Extensions enabled**: none

## Traceability (Requirements → Implementation)
| Requirement | Implemented by |
|---|---|
| FR-1 Shorten URL | `service.create_short_link` + `POST /shorten` |
| FR-2 Redirect | `service.resolve` + `GET /{code}` |
| FR-3 Validation (BR-1) | `service.validate_url` |
| FR-4 Visit counter (BR-5) | `repository.increment_visits` |
| FR-5 Duplicate detection (BR-3) | `repository.find_by_long_url` |
| BR-2 Code generation | `service.generate_code` |
| NFR-2 Persistence (BR-6) | `repository` + `db.init_db` (SQLite) |
| Web form / result / 404 | Jinja2 templates + routes |

## Target Code Layout (workspace root: /Users/thomas98/linkz)
```
app/
  __init__.py
  config.py          # base settings (code length, alphabet, base URL, db path)
  db.py              # SQLite connection + schema init
  models.py          # Link dataclass
  repository.py      # Repository layer (data access)
  service.py         # Business logic layer
  main.py            # FastAPI app + routes (API layer) + template wiring
  templates/
    index.html       # home + shorten form
    result.html      # short link + copy button
    404.html         # not found
tests/
  conftest.py        # test fixtures (temp DB)
  test_service.py    # business logic unit tests
  test_repository.py # repository unit tests
  test_api.py        # API/integration tests (TestClient)
requirements.txt
README.md
```
Documentation summaries → `aidlc-docs/construction/url-shortener-service/code/` (markdown only).

---

## Execution Steps

- [x] **Step 1 — Project Structure Setup**: Create `app/`, `app/templates/`, `tests/` and `app/__init__.py`.
- [x] **Step 2 — Config**: `app/config.py` — code length (6), base62 alphabet, max collision retries, default base URL, DB path (env-overridable).
- [x] **Step 3 — Domain Model**: `app/models.py` — `Link` dataclass matching domain-entities.md.
- [x] **Step 4 — Repository Layer**: `app/db.py` (connection + `init_db`) and `app/repository.py` (`add`, `find_by_code`, `find_by_long_url`, `code_exists`, `increment_visits`).
- [x] **Step 5 — Repository Unit Tests**: `tests/test_repository.py` (+ `tests/conftest.py` temp-DB fixture).
- [x] **Step 6 — Business Logic Layer**: `app/service.py` — `validate_url` (BR-1), `generate_code` (BR-2), `create_short_link` (Op-1 incl. dedup BR-3), `resolve` (Op-2 incl. counter BR-5). Technology-agnostic, takes a repository.
- [x] **Step 7 — Business Logic Unit Tests**: `tests/test_service.py` — validation cases, code format, collision retry, dedup, redirect resolution, not-found.
- [x] **Step 8 — API Layer**: `app/main.py` — FastAPI app, `GET /` (form), `POST /shorten` (create → result), `GET /{code}` (302 redirect / 404), startup DB init, Jinja2 wiring. Reserve `/`, `/shorten` from code space.
- [x] **Step 9 — Frontend Templates**: `index.html`, `result.html` (copy button + `data-testid`s), `404.html`.
- [x] **Step 10 — API/Integration Tests**: `tests/test_api.py` — end-to-end create→redirect, invalid URL rejection, unknown code 404, duplicate returns same code, counter increments.
- [x] **Step 11 — Dependencies**: `requirements.txt` (fastapi, uvicorn, jinja2, httpx, pytest).
- [x] **Step 12 — Docs**: `README.md` (run + test instructions) and `aidlc-docs/construction/url-shortener-service/code/code-summary.md`.

## Notes
- No separate DB migration script: schema is created idempotently by `db.init_db()` on startup (SQLite, BR-6).
- UI elements get stable `data-testid` attributes per automation-friendly rules.
- Tests are generated here but executed in the **Build and Test** stage.
