# Unit Test Execution

## Run Unit Tests

### 1. Execute the unit tests
```bash
pytest tests/test_service.py tests/test_repository.py -q
```
> Note: scope to `tests/` (not the repo root) so the unrelated `aidlc-workflows/` framework tests are not collected.

### 2. Review Test Results
- **Expected**: all tests pass, 0 failures
- **Coverage areas**:
  - `test_service.py` — URL validation (BR-1), code generation + collision retry (BR-2), create + dedup (BR-3), resolve + visit counter (BR-5), not-found
  - `test_repository.py` — add/find by code, exact-match find by long_url, code_exists, increment_visits, persistence across connections (BR-6)

### 3. Fix Failing Tests
1. Read the failing assertion in the pytest output.
2. Fix the code in `app/`.
3. Re-run until green.
