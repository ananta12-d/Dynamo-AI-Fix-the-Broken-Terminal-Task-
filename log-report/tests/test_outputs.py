import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def get_report_data():
    with open(REPORT_PATH, "r") as f:
        return json.load(f)

def test_report_exists_and_valid():
    """Criterion 1: The file /app/report.json must exist and be valid JSON."""
    assert REPORT_PATH.exists(), "report.json does not exist."
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty."
    try:
        get_report_data()
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON."

def test_total_requests():
    """Criterion 2: It must contain the key 'total_requests' with the correct total number of requests."""
    data = get_report_data()
    assert "total_requests" in data, "Missing 'total_requests' key."
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"

def test_unique_ips():
    """Criterion 3: It must contain the key 'unique_ips' with the correct count of unique IP addresses."""
    data = get_report_data()
    assert "unique_ips" in data, "Missing 'unique_ips' key."
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"

def test_top_path():
    """Criterion 4: It must contain the key 'top_path' with the correct most frequently requested path."""
    data = get_report_data()
    assert "top_path" in data, "Missing 'top_path' key."
    assert data["top_path"] == "/index.html", f"Expected top path to be '/index.html', got {data['top_path']}"