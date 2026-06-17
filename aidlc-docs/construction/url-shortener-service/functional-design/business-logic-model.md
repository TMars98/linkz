# Business Logic Model — url-shortener-service

Technology-agnostic description of the core operations. (Infrastructure/tech choices are covered later in Code Generation.)

## Operation 1: Create Short Link
**Input**: a raw `long_url` string (from the web form).
**Output**: a `code` (and thus the full short link `<base_url>/<code>`), or a validation error.

**Flow**:
```
1. Trim surrounding whitespace from long_url.
2. Validate (BR-1):
   - parse as URL; require scheme in {http, https} and a non-empty host.
   - if invalid -> return ValidationError (no record created). STOP.
3. Duplicate check (BR-3):
   - find existing Link where long_url == trimmed input (exact match).
   - if found -> return existing Link.code. STOP.
4. Generate code (BR-2):
   - loop (max N attempts):
       candidate = random base62 string, length 6
       if no Link exists with code == candidate -> use candidate; break
   - if all attempts collide -> return InternalError. STOP.
5. Persist new Link { code, long_url, visit_count = 0, created_at = now }.
6. Return Link.code.
```

## Operation 2: Resolve / Redirect
**Input**: a `code` from the URL path.
**Output**: a 302 redirect to `long_url`, or a 404.

**Flow**:
```
1. Look up Link by code.
2. If not found -> return NotFound (HTTP 404). STOP.
3. Increment visit_count by 1 and persist (BR-5).
4. Return Redirect(long_url, status = 302).  (BR-4)
```

## Data Flow Summary
```
[Web Form] --long_url--> (Create Short Link) --code--> [Result Page: short link + copy]
                                |
                                v
                          [Link store (SQLite)]
                                ^
                                |
[Browser visits /code] --> (Resolve / Redirect) --302--> [Original URL]
```

## Error Handling Summary
| Error | Where | User-visible result |
|---|---|---|
| ValidationError | Create step 2 | Form re-shown with a clear error message |
| InternalError (code exhaustion) | Create step 4 | Generic error message (extremely unlikely) |
| NotFound | Resolve step 2 | 404 page: "short link not found" |
