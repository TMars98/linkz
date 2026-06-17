# Performance Test Instructions

## Status: N/A for this version

No performance, throughput, or concurrency requirements were defined (Requirements:
local single-user app; NFR stages skipped; Resiliency extension opted out).

If performance testing becomes relevant later (e.g. before deploying for shared use),
a simple starting point:

```bash
# Example only — not required for the current local-only scope
pip install locust   # or use hey / wrk / k6
hey -n 1000 -c 20 http://localhost:8000/<code>
```
Targets would need to be defined first (response time, throughput, error rate).
