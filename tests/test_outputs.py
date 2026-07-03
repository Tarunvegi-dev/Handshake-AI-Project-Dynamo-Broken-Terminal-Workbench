import json
import re
from collections import Counter
from pathlib import Path

def test_report_exists():
    """1. The agent must produce a valid JSON report file located exactly at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found at /app/report.json"

def test_report_contents():
    """2. The JSON report must include the correct calculation keys and values."""
    report_path = Path("/app/report.json")
    
    with open(report_path, "r") as f:
        data = json.load(f)
        
    assert "total_requests" in data, "Missing 'total_requests' key"
    assert "unique_ips" in data, "Missing 'unique_ips' key"
    assert "top_path" in data, "Missing 'top_path' key"

    total_requests = 0
    ips = set()
    paths = Counter()
    with open("/app/access.log", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total_requests += 1
            ips.add(line.split()[0])
            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1

    assert data["total_requests"] == total_requests
    assert data["unique_ips"] == len(ips)
    assert data["top_path"] == paths.most_common(1)[0][0]
