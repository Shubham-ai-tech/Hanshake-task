There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` (integer) — the number of non-empty log lines.
2. `unique_ips` (integer) — the number of distinct client IP addresses (the
   first field of each log line).
3. `top_path` (string) — the request path (e.g. `/index.html`) that appears
   most often across all requests. Ties may be broken by any consistent rule.

Example shape of `/app/report.json` (values are illustrative only, not the
answer for this log):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/some/path"}
```
