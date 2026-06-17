# Business Rules — url-shortener-service

## BR-1: URL Validation
- A submitted `long_url` MUST parse as a valid absolute URL.
- The scheme MUST be `http` or `https` (case-insensitive). All other schemes (e.g. `ftp`, `javascript`, `file`, `mailto`) are rejected.
- The URL MUST have a non-empty host.
- Surrounding whitespace is trimmed before validation.
- On failure: no record is created; a clear validation error is returned to the user.

## BR-2: Short-Code Generation
- The `code` is a random string of length **6** drawn from the base62 alphabet `[a-zA-Z0-9]`.
- Generation uses a cryptographically reasonable random source.
- **Collision handling**: if a generated code already exists, regenerate. Retry up to a fixed bound (e.g. 5 attempts); if still colliding, surface an internal error (astronomically unlikely at this scale).

## BR-3: Duplicate Detection (Exact Match)
- Before creating a new link, look up an existing `Link` whose `long_url` exactly equals the submitted (whitespace-trimmed) URL.
- Comparison is **byte-for-byte exact** — no scheme/host lowercasing, no path normalization.
- If a match exists, return the existing `code` (no new record is created).
- If no match exists, create a new `Link` with a freshly generated `code`.

## BR-4: Redirect Behavior
- `GET /<code>` looks up the `Link` by `code`.
- If found: increment `visit_count` by 1 (persisted), then issue an HTTP **302 Found** redirect to `long_url`.
- If not found: return HTTP **404** with a friendly "short link not found" message.
- The reserved root path and application routes (e.g. the home/form page) are never issued as codes.

## BR-5: Visit Counting
- `visit_count` increments once per successful redirect served.
- Counting applies only to the redirect route — not to viewing the home page or creating a link.

## BR-6: Persistence
- All `Link` records and their `visit_count` values persist across application restarts (stored in SQLite).
- The database and schema are created automatically on first run if absent.

## Validation Error / Edge Summary
| Scenario | Result |
|---|---|
| Empty input | Validation error, no record |
| Non-http(s) scheme | Validation error, no record |
| Malformed URL (no host) | Validation error, no record |
| Valid new URL | New `Link` created, code returned |
| Valid URL already shortened | Existing code returned (BR-3) |
| Visit known code | 302 redirect + counter++ |
| Visit unknown code | 404 friendly message |
