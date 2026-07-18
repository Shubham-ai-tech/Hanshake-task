Parse the Apache-style access log at `/app/access.log` and write a JSON summary
report to `/app/report.json`.

The report must be a valid JSON object with exactly these three keys:

1. **`total_requests`** (integer) — the count of non-empty lines in the access log.

2. **`unique_ips`** (integer) — the count of distinct client IP addresses. The IP
   address is the first field (whitespace-delimited) of each log line.

3. **`top_path`** (string) — the HTTP request path that appears most frequently
   across all requests. Extract the path from the HTTP request line using the
   pattern `"(GET|POST|PUT|DELETE|HEAD|PATCH) /path HTTP/...` — the path is the
   second token after the HTTP method. If there is a tie for most frequent, any
   consistent tie-breaking rule is acceptable.

Example `/app/report.json` (values are illustrative and do NOT match the actual
log):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/some/path"}
```

Success criteria:
- The file `/app/report.json` exists.
- It contains a valid JSON object.
- It has exactly the three keys above, with no extra or missing keys.
- `total_requests` is an integer with the correct count.
- `unique_ips` is an integer with the correct count.
- `top_path` is a string with the correct path.
