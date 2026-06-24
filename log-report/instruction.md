There is an access log in the working directory at `/app/access.log`.

Analyze the traffic and create a JSON summary report at `/app/report.json`. Your solution must meet the following exact criteria:

1. The file `/app/report.json` must exist and be valid JSON.
2. It must contain the key "total_requests" with the total number of requests.
3. It must contain the key "unique_ips" with the count of unique IP addresses.
4. It must contain the key "top_path" with the most frequently requested path.