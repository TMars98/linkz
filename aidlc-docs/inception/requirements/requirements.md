# Requirements — URL Shortener (linkz)

## Intent Analysis Summary
- **User Request**: "Build a URL shortener. Paste a long URL, get a short code back, and visiting the code redirects to the original."
- **Request Type**: New Project (greenfield)
- **Scope Estimate**: Single Component (one small web service)
- **Complexity Estimate**: Moderate (simple core, with a few supporting features)
- **Extensions Enabled**: None (Security, Resiliency, Property-Based Testing all opted out)

## Confirmed Decisions (from clarifying questions)
| # | Topic | Decision |
|---|---|---|
| Q1 | Interface | Web page (HTML form) backed by the same service |
| Q2 | Backend stack | Python — **FastAPI** (chosen for built-in routing, redirects, and easy local run via Uvicorn) |
| Q3 | Storage | **SQLite** (single-file, zero-setup) |
| Q4 | Short-code generation | AI default → **random 6-character base62 code** (`[a-zA-Z0-9]`) with collision-retry |
| Q5 | Feature scope | Core + input validation + click counter + duplicate detection (expiration NOT included) |
| Q6 | Runtime | Local machine only |

## Functional Requirements

### FR-1: Shorten a URL (Core)
- The user submits a long URL via an HTML form on the web page.
- The system returns a short link of the form `http://<host>/<code>`.
- The short `code` is a random 6-character base62 string, regenerated on the rare event of a collision.

### FR-2: Redirect (Core)
- Visiting `GET /<code>` issues an HTTP redirect (301/302) to the original long URL.
- An unknown code returns an HTTP 404 with a friendly message.

### FR-3: Input Validation (Q5-B)
- Submitted URLs must be well-formed and use the `http` or `https` scheme.
- Invalid or unsupported URLs are rejected with a clear error message shown on the web page (no record is created).

### FR-4: Click / Visit Counter (Q5-C)
- Each successful redirect increments a per-link visit counter.
- The counter is persisted with the link record.

### FR-5: Duplicate Detection (Q5-E)
- When a long URL that already exists is submitted again, the system returns the **existing** short code instead of creating a new record.
- Equivalence is based on the exact normalized long-URL string.

### Out of Scope (this version)
- Link expiration (Q5-D not selected).
- User accounts / authentication.
- Custom aliases.
- Analytics beyond a simple visit count.

## Non-Functional Requirements

### NFR-1: Simplicity & Local Operation
- Runs on a local machine with a single command (e.g. `uvicorn`), minimal dependencies.
- SQLite database file created automatically on first run.

### NFR-2: Persistence
- Link mappings and visit counts survive process restarts (stored in SQLite).

### NFR-3: Usability
- The web page allows pasting a URL, submitting, and copying the resulting short link.
- Clear, human-readable error and not-found messages.

### NFR-4: Correctness of Codes
- Short codes are unique; collisions are detected and avoided.
- Redirects resolve to the exact original URL.

### NFR-5: Testability
- Core logic (code generation, validation, store/lookup, dedup, counter) is covered by automated tests.
- Note: Property-Based Testing extension is disabled; standard example-based unit/integration tests will be used.

## Assumptions
- Single-process, single-user local usage — no concurrency hardening or rate limiting required (Security & Resiliency extensions opted out).
- "Local machine only" means HTTP over `localhost`; no TLS, domain, or deployment infrastructure needed.
- FastAPI selected over Flask for first-class async redirects and automatic API docs; this remains an internal implementation choice and can be revisited.

## Key Requirements Summary
A small, local, single-service **Python/FastAPI + SQLite** URL shortener with a web form. Core flow is shorten → return short link → redirect. Beyond core, it validates input URLs, counts visits per link, and reuses the existing code for duplicate long URLs. Expiration, auth, and custom aliases are out of scope. No AI-DLC extensions are enforced.
