The server access log is at /app/access.log. Each non-empty line is one Apache-style combined-log request. Analyze it and write /app/report.json.

Your report must satisfy all of the following:
1. /app/report.json exists.
2. It is valid JSON containing exactly the keys "total_requests", "unique_ips", and "top_path" (no extra keys).
3. "total_requests" equals the number of non-empty lines in /app/access.log.
4. "unique_ips" equals the number of distinct client IP addresses (the first whitespace-delimited field on each line).
5. "top_path" is the URI path from the HTTP request line that appears on the greatest number of log lines; if multiple paths tie for the maximum, choose the path whose first occurrence appears earliest in the file.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
