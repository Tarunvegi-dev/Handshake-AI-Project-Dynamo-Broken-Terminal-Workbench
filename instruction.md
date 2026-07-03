There is an access log located at /app/access.log. Analyze the traffic data in this log and summarize the findings into a structured JSON report.

Save the final summary report exactly to the absolute file path: /app/report.json

Success Criteria:
1. The agent must produce a valid JSON report file located exactly at /app/report.json.
2. The JSON report must include the correct calculation keys: "total_requests" (integer count of all log rows), "unique_ips" (integer count of distinct client IPs), and "top_path" (the most frequently requested URL path string).