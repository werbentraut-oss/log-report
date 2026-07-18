Analyze the Apache-style access log at /app/access.log and create a JSON report at /app/report.json.

Success criteria:

1. The output file must be valid JSON.
2. The JSON object must contain exactly these keys:
   - total_requests
   - unique_ips
   - top_path
3. total_requests must equal the number of non-empty log lines.
4. unique_ips must equal the number of distinct client IP addresses.
5. top_path must equal the most frequently requested path across all supported HTTP methods.
6. For the provided access log, the report must be:
   {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}